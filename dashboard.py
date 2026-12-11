def get_dashboard(user, deployments):
    """Return a summary of a user's recent deployments."""
    d = {
        "user": user,
        "total": len(deployments),
        "latest": deployments[-1] if deployments else None,
    }
    return d
