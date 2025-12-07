import argparse
import sys
from datetime import datetime
from src import data_manager

def start(project_name: str):
    """Starts tracking time for a project."""
    data = data_manager.read_data()
    if data.get("active_session"):
        print(f"Error: A session for project '{data['active_session']['project_name']}' is already active.", file=sys.stderr)
        sys.exit(1)
    
    data["active_session"] = {
        "project_name": project_name,
        "start_time": datetime.now().isoformat()
    }
    
    if project_name not in data["projects"]:
        data["projects"][project_name] = []
        
    data_manager.write_data(data)
    print(f"Starting time tracking for project: {project_name}")

def stop():
    """Stops tracking time for the current project."""
    data = data_manager.read_data()
    active_session = data.get("active_session")
    
    if not active_session:
        print("Error: No active session to stop.", file=sys.stderr)
        sys.exit(1)
        
    project_name = active_session["project_name"]
    start_time = datetime.fromisoformat(active_session["start_time"])
    end_time = datetime.now()
    duration = (end_time - start_time).total_seconds()
    
    data["projects"][project_name].append({
        "start_time": start_time.isoformat(),
        "end_time": end_time.isoformat(),
        "duration": duration
    })
    
    data["active_session"] = None
    data_manager.write_data(data)
    
    print(f"Stopped time tracking for project: {project_name}. Duration: {duration:.2f} seconds.")

def status():
    """Shows the current project being tracked and the elapsed time."""
    data = data_manager.read_data()
    active_session = data.get("active_session")
    
    if not active_session:
        print("No active time tracking session.")
        return
        
    project_name = active_session["project_name"]
    start_time = datetime.fromisoformat(active_session["start_time"])
    elapsed_time = (datetime.now() - start_time).total_seconds()
    
    print(f"Active session for project '{project_name}'.")
    print(f"Elapsed time: {elapsed_time:.2f} seconds.")

def log():
    """Displays a log of all tracked time for all projects."""
    data = data_manager.read_data()
    if not data["projects"]:
        print("No projects found.")
        return

    for project_name, sessions in data["projects"].items():
        print(f"\nProject: {project_name}")
        if not sessions:
            print("  No sessions recorded.")
            continue
        for i, session in enumerate(sessions):
            start = datetime.fromisoformat(session['start_time']).strftime('%Y-%m-%d %H:%M:%S')
            end = datetime.fromisoformat(session['end_time']).strftime('%Y-%m-%d %H:%M:%S')
            duration = session['duration']
            print(f"  Session {i+1}:")
            print(f"    Start: {start}")
            print(f"    End:   {end}")
            print(f"    Duration: {duration:.2f} seconds")

def report(project_name: str):
    """Shows a summary report for a specific project."""
    data = data_manager.read_data()
    if project_name not in data["projects"]:
        print(f"Error: Project '{project_name}' not found.", file=sys.stderr)
        sys.exit(1)

    sessions = data["projects"][project_name]
    if not sessions:
        print(f"No sessions recorded for project '{project_name}'.")
        return

    total_duration = sum(s['duration'] for s in sessions)
    total_sessions = len(sessions)
    
    print(f"Report for project: {project_name}")
    print(f"  Total sessions: {total_sessions}")
    print(f"  Total time spent: {total_duration:.2f} seconds")

def main(argv=None):
    """Main entry point for the application."""
    if argv is None:
        argv = sys.argv[1:]

    parser = argparse.ArgumentParser(description="A simple time tracking CLI.")
    subparsers = parser.add_subparsers(dest="command", required=True)

    # start command
    start_parser = subparsers.add_parser("start", help="Start tracking time for a project.")
    start_parser.add_argument("project_name", help="The name of the project.")

    # stop command
    subparsers.add_parser("stop", help="Stop the current tracking session.")

    # status command
    subparsers.add_parser("status", help="Show the current tracking status.")

    # log command
    subparsers.add_parser("log", help="Show all time tracking entries.")

    # report command
    report_parser = subparsers.add_parser("report", help="Show a report for a project.")
    report_parser.add_argument("project_name", help="The name of the project.")
    
    args = parser.parse_args(argv)

    if args.command == "start":
        start(args.project_name)
    elif args.command == "stop":
        stop()
    elif args.command == "status":
        status()
    elif args.command == "log":
        log()
    elif args.command == "report":
        report(args.project_name)

if __name__ == "__main__":
    main()
