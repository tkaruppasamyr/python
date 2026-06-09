#!/bin/bash


SCRIPT_USER=$(logname 2>/dev/null || who am i | awk '{print $1}')
COMPOSE_DIR="/home/$SCRIPT_USER/working/Dockerfiles/pyspark"

echo "Spark Cluster Control"
echo "====================="
echo "1) Start cluster (docker compose up)"
echo "2) Stop cluster  (docker compose down)"
echo -n "Enter choice [1/2]: "
read choice

case $choice in
    1)
        echo "Starting Spark cluster..."
        ufw allow 4050
        ufw allow 4051
        docker compose -f "$COMPOSE_DIR/docker-compose.yml" up -d
        echo "Done! Master UI: http://localhost:8081"

        ;;
    2)
        echo "Stopping Spark cluster..."
        ufw delete allow 4050
        ufw delete allow 4051
        docker compose -f "$COMPOSE_DIR/docker-compose.yml" down
        echo "Done!"
        ;;
    *)
        echo "Invalid choice. Use 1 or 2."
        exit 1
        ;;
esac