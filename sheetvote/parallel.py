"""Shared memory and process pools.  Workers are forked, so they see the big arrays without copying them (Linux)."""
from __future__ import annotations

import mmap
import multiprocessing as mp
import os

import numpy as np


def shared_zeros(shape) -> np.ndarray:
    """A zeroed array of bytes that forked workers can write into."""
    shape = tuple(int(n) for n in shape)
    return np.frombuffer(mmap.mmap(-1, max(int(np.prod(shape)), 1)), "u1")[: int(np.prod(shape))].reshape(shape)


def forked(jobs: int):
    """A pool of forked workers; everything they need must be in module globals before this is called."""
    return mp.get_context("fork").Pool(jobs)


def usable_cores() -> int:
    """Cores this process may really use (containers often show many more)."""
    cores = len(os.sched_getaffinity(0)) if hasattr(os, "sched_getaffinity") else os.cpu_count() or 1
    for quota, period in (("/sys/fs/cgroup/cpu/cpu.cfs_quota_us", "/sys/fs/cgroup/cpu/cpu.cfs_period_us"),):
        try:
            limit = int(open(quota).read()) / int(open(period).read())
            if limit > 0:
                cores = min(cores, int(limit))
        except (OSError, ValueError):
            pass
    try:                                                         # the same limit in the newer cgroup layout
        quota, period = open("/sys/fs/cgroup/cpu.max").read().split()
        if quota != "max":
            cores = min(cores, int(int(quota) / int(period)))
    except (OSError, ValueError):
        pass
    return max(1, cores)
