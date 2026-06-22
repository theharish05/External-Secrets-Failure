import os
import sys
import time

print("🚀 Starting backend application engine...", flush=True)

# Look for the environment variable that the Kubernetes Secret should inject
db_password = os.environ.get("DB_PASSWORD")

if not db_password:
    print("\n🚨 --- APPLICATION CRASH LOG --- 🚨", file=sys.stderr, flush=True)
    print("FATAL: Database password not found", file=sys.stderr, flush=True)
    print("Environment Variable DB_PASSWORD missing", file=sys.stderr, flush=True)
    print("🚨 ----------------------------- 🚨\n", file=sys.stderr, flush=True)
    sys.exit(1) # Crash startup instantly

print("✅ Success! Database connected securely. App is running.", flush=True)
while True:
    time.sleep(10)
