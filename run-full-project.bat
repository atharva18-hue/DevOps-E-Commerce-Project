@echo off
cd C:\Users\HP\DevOps-Ecommerce-Project

echo.
echo 🚀 1. Building & running Docker Compose microservices...
docker-compose build
docker-compose up -d
timeout /t 5

echo.
echo ✅ Docker Compose services started!

echo.
echo 🚀 2. Applying Kubernetes deployments and services...
kubectl apply -f kubernetes/namespaces.yaml
kubectl apply -f kubernetes/product-deployment.yaml
kubectl apply -f kubernetes/order-deployment.yaml
kubectl apply -f kubernetes/frontend-deployment.yaml
kubectl apply -f kubernetes/product-service.yaml
kubectl apply -f kubernetes/order-service.yaml
kubectl apply -f kubernetes/frontend-service.yaml
kubectl apply -f kubernetes/ingress.yaml
timeout /t 5

echo.
echo ✅ Kubernetes pods & services applied!
kubectl get pods
kubectl get svc

echo.
echo 🚀 3. Deploying Logging stack (ELK + Fluentd)...
kubectl apply -f logging/elasticsearch.yaml
kubectl apply -f logging/kibana.yaml
kubectl apply -f logging/fluentd.yaml
timeout /t 5

echo.
echo ✅ Logging stack started! Access Kibana at http://localhost:5601

echo.
echo 🚀 4. Deploying Monitoring stack (Prometheus + Grafana + Alertmanager)...
kubectl apply -f monitoring/prometheus-deployment.yaml
kubectl apply -f monitoring/grafana-deployment.yaml
kubectl apply -f monitoring/alertmanager.yaml
timeout /t 5

echo.
echo ✅ Monitoring stack started! Access Grafana at http://localhost:3000

echo.
echo 🎉 Full DevOps-Ecommerce-Project setup complete!
pause
