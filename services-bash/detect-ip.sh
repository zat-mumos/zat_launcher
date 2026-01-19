#!/bin/bash

# IP Detection Script
# Automatically finds the first non-localhost IP address

detect_ip() {
    # Try different methods to get the IP address
    local ip=""
    
    # Method 1: Get IP from network interfaces
    ip=$(ip route get 1 2>/dev/null | awk '{print $7; exit}')
    
    # Method 2: Alternative approach if above fails
    if [ -z "$ip" ] || [ "$ip" == "" ]; then
        ip=$(hostname -I 2>/dev/null | awk '{print $1}')
    fi
    
    # Method 3: Fallback to localhost
    if [ -z "$ip" ] || [ "$ip" == "" ]; then
        ip="localhost"
        echo "Warning: Could not detect IP, falling back to localhost" >&2
    fi
    
    echo "$ip"
}

# Export the detected IP
DETECTED_IP=$(detect_ip)
echo "$DETECTED_IP"
export SERVER_IP="$DETECTED_IP"
