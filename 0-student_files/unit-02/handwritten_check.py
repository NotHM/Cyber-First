"""Unit 02 Paper-to-Code Verification Check."""

P1_USABLE_RAM_GB = 0         # TODO: Usable guest RAM on a 64GB ESXi host keeping 4GB for HostOS
P2_BACKUP_COPIES_MIN = 0     # TODO: Minimum total copies in 3-2-1 backup rule
P3_GPL_CLOSED_OK = True      # TODO: Can you bundle GPL-3.0 code inside proprietary closed-source software? (True/False)


def max_equal_vms(host_ram_gb: int, host_reserve_gb: int, per_vm_gb: int) -> int:
    """Refactored formula for N_vms = (R_host - R_reserve) // R_vm."""
    raise NotImplementedError("TODO: Transcribe your handwritten formula.")
