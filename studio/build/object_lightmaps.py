# The lightmaps of a slot's buildings and props, under the slot's own number.
#
# A level's lightmaps/lightmaps.res holds the light baked onto its objects, one
# .olm each, named by the level's own path: LOCAL:missions/location0/level1/
# lightmaps/obj00014_00000.olm. A slot is a copy of its base level, and copied,
# those names still said level1 in a slot that is level15: the game, looking for
# level15's, found none, and every building and prop of the level was drawn flat,
# with none of its light and shade (seen in the game, 2026-12-24; found by
# Zeeshan-Khan17, issue #20). So each name is put under the slot's number: on
# every Apply, which mends a slot made before this too, and when slots are moved.
#
# The archive is IRES in an ILFF: a 20-byte header (ILFF, total length, 4, 0,
# IRES), then NAME and BODY chunks in turn, each a 16-byte head (tag, length,
# alignment 4, the distance to the next chunk, 0 on the last), the data and its
# padding to 4. Only the names change; every body stays byte for byte.
import os, re, struct, tempfile
from pathlib import Path

from studio import protect

ARCHIVE = Path("lightmaps") / "lightmaps.res"
_HEAD = struct.Struct("<4sIII")
_NAME = re.compile(rb"(LOCAL:missions/location0/level)\d+(/lightmaps/[^\x00]+\x00)", re.I)


def retarget(data, level):
    """The archive with its object lightmap names under level's path. Raises
    ValueError for an archive this does not understand, and changes nothing then."""
    if len(data) < 20 or data[:4] != b"ILFF" or data[16:20] != b"IRES" \
            or struct.unpack_from("<III", data, 4) != (len(data), 4, 0):
        raise ValueError("not an object lightmap archive")
    out, pos, want = bytearray(data[:20]), 20, b"NAME"
    while pos < len(data):
        if pos + _HEAD.size > len(data):
            raise ValueError("a chunk is cut short at byte %d" % pos)
        tag, size, align, link = _HEAD.unpack_from(data, pos)
        span = 16 + size + (-size % 4)
        end = pos + span
        if tag != want or align != 4 or end > len(data) or link != (0 if end == len(data) else span):
            raise ValueError("an unexpected chunk at byte %d" % pos)
        chunk = data[pos:end]
        if tag == b"NAME":
            m = _NAME.fullmatch(chunk[16:16 + size])
            if m:
                name = m.group(1) + str(level).encode("ascii") + m.group(2)
                pad = bytes(-len(name) % 4)
                chunk = _HEAD.pack(tag, len(name), 4, 0 if end == len(data) else 16 + len(name) + len(pad)) + name + pad
        out += chunk
        pos = end
        want = b"BODY" if tag == b"NAME" else b"NAME"
    if want == b"BODY":
        raise ValueError("a name with no body after it")
    struct.pack_into("<I", out, 4, len(out))
    return bytes(out)


def correct_slot(slot, log=print):
    """Put slot's object lightmaps under its own number. True if anything changed."""
    path = protect.assert_writable(Path(slot) / ARCHIVE)
    if not path.exists():
        return False
    found = protect.slot_of(path)
    if not found or found[0] < protect.FIRST_CUSTOM:
        raise protect.ProtectedPath("%s is not a slot of the studio's" % path)
    level = found[0]
    data = path.read_bytes()
    new = retarget(data, level)
    if new == data:
        return False
    # whole or not at all: written beside it, then put in its place
    fd, tmp = tempfile.mkstemp(dir=str(path.parent), prefix=".lightmaps-")
    try:
        with os.fdopen(fd, "wb") as f:
            f.write(new)
        os.replace(tmp, path)
    finally:
        if os.path.exists(tmp):
            os.unlink(tmp)
    log("the level's object lightmaps put under level%d (a copy kept its base level's names, and its "
        "buildings were drawn without their light)" % level)
    return True
