#!/bin/bash

# React App Startup Script with Dynamic IP Detection
REACT_APP_DIR="/home/zat/zat_ws/src/zat_user_interface/control_panel"
SERVICE_NAME="react-app"

# Source configuration
if [ -f /etc/zat-app.conf ]; then
    source /etc/zat-app.conf
fi

# Detect IP if not set
if [ -z "$SERVER_IP" ]; then
    SERVER_IP=$(/usr/local/bin/detect-ip.sh | tail -1)
fi

FLASK_URL="http://$SERVER_IP:$FLASK_PORT"

# Function to check if Flask server is ready
check_flask_ready() {
    echo "Checking Flask server at: http://$SERVER_IP:$FLASK_PORT"
    for i in $(seq 1 $MAX_RETRIES); do
        # Use curl with GET request to a working endpoint
        if curl -s -f --connect-timeout 10 "http://$SERVER_IP:$FLASK_PORT" > /dev/null 2>&1; then
            echo "Flask server is ready and responding!"
            return 0
        fi
        echo "Waiting for Flask server... Attempt $i/$MAX_RETRIES"
        sleep $RETRY_DELAY
    done
    echo "Error: Flask server not ready after $MAX_RETRIES attempts"
    return 1
}


# Function to update React config with current IP
update_react_config() {
    local config_file="$REACT_APP_DIR/src/configs/config.js"
    local temp_file="/tmp/config.js.tmp"
    
    if [ -f "$config_file" ]; then
        echo "Updating React config with IP: $SERVER_IP"
        # Create new config content
        cat > "$temp_file" << EOF
export const SERVER_CONFIG = {
  BASE_URL: "http://$SERVER_IP:$FLASK_PORT"
};
EOF
        mv "$temp_file" "$config_file"
        echo "React config updated successfully"
    else
        echo "Warning: React config file not found at $config_file"
        # Create the config file if it doesn't exist
        mkdir -p "$(dirname "$config_file")"
        cat > "$config_file" << EOF
export const SERVER_CONFIG = {
  BASE_URL: "http://$SERVER_IP:$FLASK_PORT"
};
EOF
        echo "Created new React config file"
    fi
}

# Main execution
echo "========================================="
echo "Starting React App"
echo "Time: $(date)"
echo "Server IP: $SERVER_IP"
echo "Flask URL: $FLASK_URL"
echo "========================================="

cd $REACT_APP_DIR || exit 1

# Update React configuration with current IP
update_react_config

# Wait for Flask server
if check_flask_ready; then
    export HOST=$SERVER_IP
    echo "Starting React application..."
    # ( sleep 3 && xdg-open http://$SERVER_IP:3000 ) &
    exec npm start
else
    echo "Failed to start React app: Flask server not available"
    exit 1
fi
