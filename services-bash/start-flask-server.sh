#!/bin/bash

# Flask Server Startup Script with Auto-Restart
FLASK_DIR="/home/zat/zat_ws/src/zat_servers/zat_http_server/src"
SERVICE_NAME="flask-server"

# Source configuration
if [ -f /etc/zat-app.conf ]; then
    source /etc/zat-app.conf
fi

# Detect IP if not set
if [ -z "$SERVER_IP" ]; then
    SERVER_IP=$(/usr/local/bin/detect-ip.sh | tail -1)
fi

cd $FLASK_DIR || exit 1

echo "========================================="
echo "Starting Flask Server"
echo "Time: $(date)"
echo "IP Address: $SERVER_IP"
echo "Port: $FLASK_PORT"
echo "========================================="

# Set environment variable for Flask to bind to all interfaces
export FLASK_HOST="0.0.0.0"

# Start Flask server
exec python3 -m zat_http_server.app --host 0.0.0.0 --port 5000
