import os
import sqlite3
import json

def explore_sqlite_storage():
    appdata = os.environ.get('APPDATA')
    if not appdata:
        return

    workspace_storage_path = os.path.join(appdata, 'Code', 'User', 'workspaceStorage')
    if not os.path.exists(workspace_storage_path):
        return

    print(f"Scanning SQLite databases in: {workspace_storage_path}")
    
    for folder in os.listdir(workspace_storage_path):
        folder_path = os.path.join(workspace_storage_path, folder)
        db_path = os.path.join(folder_path, 'state.vscdb')
        
        if os.path.exists(db_path):
            try:
                conn = sqlite3.connect(db_path)
                cursor = conn.cursor()
                cursor.execute("SELECT key, value FROM ItemTable WHERE key LIKE '%copilot%' OR key LIKE '%chat%'")
                rows = cursor.fetchall()
                if rows:
                    print(f"\nFound in workspace: {folder}")
                    for key, value in rows:
                        print(f"  Key: {key}")
                        if 'chat' in key.lower():
                            try:
                                parsed = json.loads(value)
                                print(f"    Sample: {str(parsed)[:200]}")
                            except:
                                print(f"    Value length: {len(value)}")
                conn.close()
            except Exception as e:
                # Some databases might be locked
                pass

if __name__ == "__main__":
    explore_sqlite_storage()
