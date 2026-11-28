# Discord VPS Bot Configuration
# Keep this file private. Never upload your bot token to GitHub.

BOT_TOKEN = "MTU3NjA4NDg4MjQ3NDU0MTE0OQ.G3ztaw.3qY9zB_1DfEc90BNneQ7p6zDSa4ex7MH8sMO1Y"

# Discord user IDs allowed to use /admin-vps-list
ADMIN_IDS = [
    1320732831424450561,
]

# ONE fixed resource allocation for EVERY user's VPS.
# Change these three values to change the allocation for all new VPS instances.
VPS_RESOURCES = {
    "ram_gb": 24,
    "cpu": 4,
    "disk_gb": 50,
}

# IMPORTANT:
# The current PRoot backend records/displays these allocations but does NOT enforce
# RAM/CPU limits or a hard disk quota. Real enforcement requires cgroups and
# filesystem quotas (or a container/VM backend configured with hard limits).
