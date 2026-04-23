import random
import pandas as pd

random.seed(42)

NUM_ROWS = 1500

branches = ["main", "dev", "feature", "hotfix"]
environments = ["dev", "staging", "prod"]

error_messages = [
    "Cannot find module",
    "Timeout while connecting to API",
    "Out of memory: process killed",
    "Disk space full",
    "ImagePullBackOff",
    "Segmentation fault",
    "Connection refused",
    "Dependency version conflict",
    "Syntax error in code",
    "Pod CrashLoopBackOff"
]

data = []

for i in range(NUM_ROWS):

    build_time = random.randint(50, 800)
    cpu = random.randint(10, 100)
    memory = random.randint(10, 100)
    test_failures = random.randint(0, 6)
    dependency_error = random.choice([0, 1])
    network_error = random.choice([0, 1])
    disk_usage = random.randint(10, 100)
    retry_count = random.randint(0, 4)
    commit_size = random.randint(1, 100)        # ✅ added
    changed_files = random.randint(1, 20)       # ✅ added
    branch = random.choice(branches)
    env = random.choice(environments)

    fail_score = 0

    if build_time > 600: fail_score += 1
    if cpu > 85: fail_score += 1
    if memory > 85: fail_score += 1
    if test_failures > 3: fail_score += 1
    if dependency_error == 1: fail_score += 1
    if network_error == 1: fail_score += 1
    if disk_usage > 90: fail_score += 1
    if retry_count > 2: fail_score += 1
    if commit_size > 80: fail_score += 1
    if changed_files > 15: fail_score += 1

    status = "FAIL" if fail_score >= 3 else "SUCCESS"

    data.append({
        "build_time": build_time,
        "cpu_usage": cpu,
        "memory_usage": memory,
        "test_failures": test_failures,
        "dependency_error": dependency_error,
        "network_error": network_error,
        "disk_usage": disk_usage,
        "retry_count": retry_count,
        "commit_size": commit_size,
        "changed_files": changed_files,
        "branch": branch,
        "environment": env,
        "status": status
    })

df = pd.DataFrame(data)

df.to_csv("cicd_dataset.csv", index=False)
print("✅ Dataset Ready")
