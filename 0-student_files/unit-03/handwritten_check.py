"""Unit 03 Paper-to-Code Verification Check."""

P1_OCTAL_RWXR_X___ = ""     # TODO: 4-digit octal for -rwxr-x---
P2_STICKY_TMP = ""          # TODO: 4-digit octal for drwxrwxrwt
P3_OWNER_0040_CAN_READ = True  # TODO: Can owner alice read a file she owns with mode 0040? (True/False)


def umask_effective_file_mode(umask_octal: str) -> str:
    """Given 3-digit umask (e.g. '027'), return default created file octal mode ('640')."""
    raise NotImplementedError("TODO: Compute 0o666 & ~umask for files.")
