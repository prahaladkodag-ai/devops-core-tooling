def get_dashboard(user, deployments):
    """Return a summary of a user's recent deployments."""
    dashboard_data = {
        "user": user,
        "total": len(deployments),
        "latest": deployments[-1] if deployments else None,
    }
    return dashboard_data
# reviewed
