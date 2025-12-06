# Stop and remove existing minio container if it exists
docker stop minio 2>/dev/null || true
docker rm minio 2>/dev/null || true

#docker compose up for minio
docker compose -f docker-compose-minio.yml up -d