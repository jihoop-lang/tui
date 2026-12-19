"""Exercise the gallery against a PTY, without a display or a shell."""

import fcntl
import os
import pty
import select
import signal
import struct
import subprocess
import sys
import termios
import time


def until(fd, marker):
    deadline = time.monotonic() + 4
    data = b""
    while marker not in data:
        wait = deadline - time.monotonic()
        assert wait > 0 and select.select([fd], [], [], wait)[0], (marker, data[-200:])
        data += os.read(fd, 16384)
    return data


def exercise(stop):
    master, slave = pty.openpty()
    try:
        def resize(cols, rows):
            fcntl.ioctl(slave, termios.TIOCSWINSZ, struct.pack("HHHH", rows, cols, 0, 0))

        resize(89, 29)
        original = termios.tcgetattr(slave)
        with subprocess.Popen(sys.argv[1:], stdin=slave, stdout=slave, stderr=slave) as proc:
            try:
                initial = until(master, b"jihoop-lang/tui")
                assert "한글".encode() in initial
                assert not termios.tcgetattr(slave)[3] & termios.ICANON
                os.write(master, b"\x1b[")
                os.write(master, b"C")
                changed = until(master, b"Apricot")
                assert len(changed) < len(initial) and b"Hello" not in changed
                resize(24, 13)
                proc.send_signal(signal.SIGWINCH)
                compact = until(master, b"q Quit")
                assert "한글".encode() in compact and "Apri…".encode() in compact
                assert b"Apricot" not in compact
                os.write(master, b"\x1b[Z")
                until(master, b"Mint")
                os.write(master, b"\t")
                until(master, "Apri…".encode())
                resize(36, 10)
                proc.send_signal(signal.SIGWINCH)
                until(master, b"Enlarge")
                resize(92, 20)
                proc.send_signal(signal.SIGWINCH)
                until(master, b"jihoop-lang/tui")
                os.write(master, b"\x1b[200~q\x03\x1b[20")
                os.write(master, b"1~\x1b[D")
                until(master, b"Mint")
                if stop:
                    proc.terminate()
                else:
                    os.write(master, b"q")
                until(master, b"\x1b[?1049l")
                assert proc.wait(4) == 0
                assert termios.tcgetattr(slave) == original
            finally:
                if proc.poll() is None:
                    proc.kill()
    finally:
        os.close(slave)
        os.close(master)


def wake():
    master, slave = pty.openpty()
    reader, writer = os.pipe()
    program = os.path.join(os.path.dirname(sys.argv[-1]), "wake")
    try:
        with subprocess.Popen([*sys.argv[1:-1], program], stdin=slave, stdout=slave, stderr=reader) as proc:
            try:
                until(master, b"asleep")
                os.write(writer, b"*")
                assert proc.wait(4) == 0
            finally:
                if proc.poll() is None:
                    proc.kill()
    finally:
        for fd in (master, slave, reader, writer):
            os.close(fd)


if __name__ == "__main__":
    assert subprocess.check_output([*sys.argv[1:], "--version"], timeout=4) == b"tui 0.1.0\n"
    wake()
    exercise(False)
    exercise(True)
    print("Version, PTY wake, compact labels, resize, paste, diff rendering, quit and SIGTERM passed")
