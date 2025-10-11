# <p align="center">🚀 <span style="color:#4CAF50">Scalable E-Commerce Microservices Platform with Automated CI/CD</span></p>

<p align="center">
  <!-- Frontend -->
  <img src="https://img.shields.io/badge/Frontend-React-blue?style=flat&logo=react&logoColor=white" alt="React"/>
  <img src="https://img.shields.io/badge/Frontend-Angular-DD0031?style=flat&logo=angular&logoColor=white" alt="Angular"/>
  
  <!-- Backend -->
  <img src="https://img.shields.io/badge/Backend-Python-3776AB?style=flat&logo=python&logoColor=white" alt="Python"/>
  <img src="https://img.shields.io/badge/Backend-Node.js-339933?style=flat&logo=node.js&logoColor=white" alt="Node.js"/>
  
  <!-- Database -->
  <img src="https://img.shields.io/badge/Database-MySQL-4479A1?style=flat&logo=mysql&logoColor=white" alt="MySQL"/>
  <img src="https://img.shields.io/badge/Database-PostgreSQL-4169E1?style=flat&logo=postgresql&logoColor=white" alt="PostgreSQL"/>
  
  <!-- Containerization -->
  <img src="https://img.shields.io/badge/Containerization-Docker-2496ED?style=flat&logo=docker&logoColor=white" alt="Docker"/>
  
  <!-- Orchestration -->
  <img src="https://img.shields.io/badge/Orchestration-Kubernetes-326CE5?style=flat&logo=kubernetes&logoColor=white" alt="Kubernetes"/>
  <img src="https://img.shields.io/badge/Orchestration-Helm-0F1C2E?style=flat&logo=helm&logoColor=white" alt="Helm"/>
  
  <!-- CI/CD -->
  <img src="https://img.shields.io/badge/CI-CD-Jenkins-D24939?style=flat&logo=jenkins&logoColor=white" alt="Jenkins"/>
  <img src="https://img.shields.io/badge/CI-CD-GitHub%20Actions-2088FF?style=flat&logo=github&logoColor=white" alt="GitHub Actions"/>
  
  <!-- Infrastructure & IaC -->
  <img src="https://img.shields.io/badge/Infrastructure-Terraform-7B42BC?style=flat&logo=terraform&logoColor=white" alt="Terraform"/>
  <img src="https://img.shields.io/badge/Infrastructure-Ansible-EE0000?style=flat&logo=ansible&logoColor=white" alt="Ansible"/>
  
  <!-- Cloud -->
  <img src="https://img.shields.io/badge/Cloud-AWS-232F3E?style=flat&logo=amazon-aws&logoColor=white" alt="AWS"/>
  
  <!-- Monitoring & Logging -->
  <img src="https://img.shields.io/badge/Monitoring-Prometheus-E6522C?style=flat&logo=prometheus&logoColor=white" alt="Prometheus"/>
  <img src="https://img.shields.io/badge/Monitoring-Grafana-F46800?style=flat&logo=grafana&logoColor=white" alt="Grafana"/>
  <img src="https://img.shields.io/badge/Logging-ELK-005571?style=flat" alt="ELK"/>
  
  <!-- Scripting -->
  <img src="https://img.shields.io/badge/Scripting-Python-3776AB?style=flat&logo=python&logoColor=white" alt="Python"/>
  <img src="https://img.shields.io/badge/Scripting-Bash-4EAA25?style=flat&logo=gnu-bash&logoColor=white" alt="Bash"/>
</p>

-------------------------------------------------------------------------------------------------------
## 🎯 Project Overview

This project is a cloud-native, production-ready, scalable e-commerce platform built using Microservices Architecture and modern DevOps automation practices.
It demonstrates how large-scale enterprises design, deploy, and manage applications that need to be highly available, secure, and scalable.

Unlike a monolithic application, the platform is divided into independent microservices for products, orders, carts, and payments. Each service runs in its own container, orchestrated by Kubernetes (EKS), and deployed automatically using CI/CD pipelines (Jenkins/GitHub Actions).

The entire infrastructure is provisioned using Infrastructure as Code (Terraform + Ansible), ensuring consistency across environments. The system is monitored in real-time using Prometheus + Grafana and logs are centralized with the ELK stack (Elasticsearch, Fluentd, Kibana).

In short, this project is not just an e-commerce app — it is a complete DevOps showcase, proving expertise in:
✔️ Cloud Computing (AWS)
✔️ CI/CD Automation
✔️ Containerization & Orchestration
✔️ Monitoring & Logging
✔️ Security Best Practices
✔️ Scalable System Design

--------------------------------------------------------------------------------------
## ✅ **Key Goals**

- 🧩 Build a **modular & scalable e-commerce system**  
- ⚡ Automate delivery with **CI/CD pipelines**  
- 📦 Use **Docker** for containerization & **Kubernetes (EKS)** for orchestration  
- 🛠️ Manage infra with **Terraform + Ansible (IaC)**  
- 📊 Implement **Monitoring, Logging, and Alerting** for production readiness  

------------------------------------------------------------------------------------

## 🛠️ Why Microservices?

Traditional monolithic applications are hard to scale and maintain. With Microservices Architecture, the platform is divided into small, independent components:

🛒 Product Service – manages product catalog.

📦 Order Service – handles customer orders.

💳 Cart & Payment Service – manages checkout and payments.

🌐 Frontend (React/Angular) – customer-facing interface.

----------------------------------------------------------------

## ✨ Advantages of Microservices:

🚀 Independent Development & Deployment

📈 Scale only the heavy-load services

🛡️ Fault Isolation – one failure won’t crash the whole system

🧰 Polyglot Development – choose the best language/tech for each service

-------------------------------------------------


## 🏗️ **Project Architecture**

**Layers:**  

**Frontend Layer – React/Angular**  
- Modern UI for browsing, ordering, payments  
- Communicates via REST APIs  

**Backend Layer – Python Flask / Node.js**  
- Product, Order, Cart, Payment services  
- Independent REST APIs & scaling  

**Database Layer – AWS RDS (MySQL/Postgres)**  
- Persistent storage for products, orders, carts, payments  

**Containerization – Docker**  
- Packages each microservice into isolated containers  

**Orchestration – Kubernetes (EKS) + Helm**  
- Auto-scaling, load balancing, auto-healing, service discovery  

**CI/CD – Jenkins + GitHub Actions**  
- Code push → test → build → DockerHub → deploy  

**Infrastructure – Terraform + Ansible**  
- Terraform → VPC, Subnets, RDS, EKS, S3, ALB, Security Groups  
- Ansible → Server configs, dependencies, deployments  

**Monitoring & Logging – Prometheus + Grafana + ELK**  
- Prometheus → metrics  
- Grafana → dashboards  
- ELK → centralized logs  
- AlertManager → Slack/Email notifications

--------------------------------------------------------------------------------

## 🔄 End-to-End Workflow

👩‍💻 User Interaction – Customer browses products & places orders on frontend.

🌐 API Calls – Frontend communicates with Product/Order/Cart/Payment services.

🛠️ Microservices Execution – Each service runs in its own Docker container (K8s pod).

🗄️ Database Ops – Data stored securely in AWS RDS.

⚙️ CI/CD Automation – Code push → Jenkins pipeline builds/tests → Docker image pushed → Deployed to EKS with Helm.

📊 Monitoring & Logging – Prometheus tracks metrics, Grafana dashboards visualize, ELK stores logs.

📈 Scaling & HA – Kubernetes autoscaling + replicas ensure high availability.

🔐 Security – AWS Secrets Manager & K8s Secrets manage credentials.

-----------------------------------------------------------------------------------------------

## ⚙️ **Technology Stack**  

| Layer              | Tools / Technologies |
|-------------------|--------------------|
| **Frontend**       | ![React](https://img.shields.io/badge/React-61DAFB?style=flat&logo=react&logoColor=black) ![Angular](https://img.shields.io/badge/Angular-DD0031?style=flat&logo=angular&logoColor=white) |
| **Backend**        | ![Python](https://img.shields.io/badge/Python-3776AB?style=flat&logo=python&logoColor=white) ![Node.js](https://img.shields.io/badge/Node.js-339933?style=flat&logo=node.js&logoColor=white) |
| **Database**       | ![MySQL](https://img.shields.io/badge/MySQL-4479A1?style=flat&logo=mysql&logoColor=white) ![PostgreSQL](https://img.shields.io/badge/PostgreSQL-4169E1?style=flat&logo=postgresql&logoColor=white) |
| **Containerization** | ![Docker](https://img.shields.io/badge/Docker-2496ED?style=flat&logo=docker&logoColor=white) |
| **Orchestration**  | ![Kubernetes](https://img.shields.io/badge/Kubernetes-326CE5?style=flat&logo=kubernetes&logoColor=white) ![Helm](https://img.shields.io/badge/Helm-0F1C2E?style=flat&logo=helm&logoColor=white) |
| **CI/CD**          | ![Jenkins](https://img.shields.io/badge/Jenkins-D24939?style=flat&logo=jenkins&logoColor=white) ![GitHub Actions](https://img.shields.io/badge/GitHub_Actions-2088FF?style=flat&logo=github&logoColor=white) |
| **Infrastructure / IaC** | ![Terraform](https://img.shields.io/badge/Terraform-7B42BC?style=flat&logo=terraform&logoColor=white) ![Ansible](https://img.shields.io/badge/Ansible-EE0000?style=flat&logo=ansible&logoColor=white) |
| **Cloud**          | ![AWS](https://img.shields.io/badge/AWS-232F3E?style=flat&logo=amazon-aws&logoColor=white) |
| **Monitoring**     | ![Prometheus](https://img.shields.io/badge/Prometheus-E6522C?style=flat&logo=prometheus&logoColor=white) ![Grafana](https://img.shields.io/badge/Grafana-F46800?style=flat&logo=grafana&logoColor=white) |
| **Logging**        | ![ELK](https://img.shields.io/badge/ELK-005571?style=flat) |
| **Scripting**      | ![Python](https://img.shields.io/badge/Python-3776AB?style=flat&logo=python&logoColor=white) ![Bash](https://img.shields.io/badge/Bash-4EAA25?style=flat&logo=gnu-bash&logoColor=white) |

-----------------------------------------------------------------------------
## 📦 Infrastructure as Code (IaC)

**Terraform**

Provisions AWS resources automatically

VPC, Subnets, RDS, EKS Cluster, S3, ALB, Security Groups

Reproducible infrastructure

**Ansible**

Configures EC2 worker nodes

Installs dependencies

Deploys apps into Kubernetes

----------------------------------------------------------------------

## 🚀 CI/CD Pipeline

Stages:

Source Stage → GitHub push triggers Jenkins pipeline

Build Stage → Jenkins builds Docker images for each microservice

Test Stage → Runs unit + integration tests

Push Stage → Images pushed to DockerHub

Deploy Stage → Helm deploys services into Kubernetes cluster

Monitor Stage → Prometheus + Grafana track application health

---------------------------------------------------------------------------------

## ✨ Benefits:

🚫 No manual deployments

⚡ Faster bug fixes & releases

🔄 Continuous delivery & zero-downtime updates

📊 Monitoring & Logging

Prometheus → Collects CPU, memory, latency, request metrics

Grafana → Dashboards with live visualizations

ELK/EFK Stack → Centralized log management with Kibana

AlertManager → Alerts DevOps team via Slack/Email


## 🔑 Why?
## Ensures high availability, quick issue detection, and proactive fixes before customers are impacted.

🔐 Security Best Practices

🔑 Secrets Management → K8s Secrets + AWS Secrets Manager

🛡️ IAM Roles → Least privilege access controls

🔒 SSL/HTTPS → Configured with AWS ALB

🌐 Network Policies → Restrict inter-service communication

📈 Scalability & Production Readiness

⚖️ Horizontal Pod Autoscaler (HPA) → Auto-scales pods dynamically

🟢 High Availability → Multiple replicas ensure zero downtime

🚧 Fault Tolerance → Service isolation prevents cascading failures

🔄 EKS Auto-Healing → Automatically replaces failed nodes

----------------------------------------------------------
## 🏃 How to Run This Project

This project can be run **locally using Docker Compose** or **on Kubernetes (Minikube / Cloud EKS)**. You can also deploy the full infrastructure with **Terraform + Ansible**. Follow the steps below:

---

## 1️⃣ Clone the Repository

git clone https://github.com/atharva18-hue/DevOps-E-Commerce-Project.git

cd DevOps-E-Commerce-Project

--------------------------------------

## 2️⃣ Run Locally with Docker Compose

**All microservices (frontend + product + order) are containerized with Docker.**

**Build Docker images:**
docker-compose build

**Start the services:**
docker-compose up -d

**Check running containers:**
docker ps

**Access Frontend:**
Open browser: http://localhost:80

**Stop all containers:**
docker-compose down

**✅ Tip: Use docker-compose logs -f to view service logs in real-time.**

------------------------------------------------------------------------

## 3️⃣ Run on Kubernetes (Minikube or Cloud Cluster)

**Start Minikube (or use your cloud EKS/GKE cluster):**
minikube start

**Create a namespace:**
kubectl create namespace devops-project

**Deploy Microservices:**

kubectl apply -f kubernetes/product-deployment.yaml -n devops-project

kubectl apply -f kubernetes/product-service.yaml -n devops-project

kubectl apply -f kubernetes/order-deployment.yaml -n devops-project

kubectl apply -f kubernetes/order-service.yaml -n devops-project

kubectl apply -f kubernetes/frontend-deployment.yaml -n devops-project

kubectl apply -f kubernetes/frontend-service.yaml -n devops-project

**Check pods and services:**
kubectl get pods -n devops-project

kubectl get svc -n devops-project

**Port forward Frontend service to local machine:**
kubectl port-forward svc/frontend-service 8080:80 -n devops-project

Access frontend: http://localhost:8080

**✅ Tip: Use kubectl logs <pod-name> -n devops-project to debug pods.**

-------------------------------------------------------------------------

## 4️⃣ Deploy with Helm (Optional)

**You can deploy the project via Helm charts:**
 **Install**
helm install devops-ecommerce ./helm-charts -n devops-project

 **Upgrade after changes**
helm upgrade devops-ecommerce ./helm-charts -n devops-project

 **Uninstall**
helm uninstall devops-ecommerce -n devops-project

**✅ Tip: Helm manages your deployments, services, and configs in one package.**

-------------------------------------------------------------------------

## 5️⃣ Infrastructure as Code (Terraform + Ansible)

**Terraform:**
cd terraform

terraform init

terraform plan

terraform apply

This creates VPC, subnets, EKS cluster, RDS, S3 buckets, and IAM roles.

**Ansible:**
cd ../ansible

ansible-playbook -i inventory playbook.yml

Installs dependencies on servers and deploys microservices.


**✅ Tip: Terraform + Ansible together enable full automation of infrastructure + deployments.**

----------------------------------------------------------------------

## 6️⃣ Verify & Access

**Frontend:** http://localhost:8080 (Docker/K8s port-forward)

**APIs: Use Postman or browser to test:**
GET /products

POST /order

**Monitoring Dashboards:**
Prometheus → http://<prometheus-ip>:9090

Grafana → http://<grafana-ip>:3000

Logging: Kibana/EFK stack to visualize logs from all services.

-------------------------------------------------------------

## 7️⃣ Stop/Teardown

**Docker Compose:**
docker-compose down

**Kubernetes:**
kubectl delete namespace devops-project

**Terraform (destroy infra):**
terraform destroy

**⚠️ Make sure to save important data before destroying resources.**

---------------------------------------------------------------------------------------

## 🤝 Contribution

Fork this repo

Create a new branch → git checkout -b feature-name

Commit your changes → git commit -m "Add feature"

Push to branch → git push origin feature-name

Open a Pull Request 🚀

---------------------------------------------------------

## 👨‍💻 Author

Name: Atharva Chavhan

📧 Email: atharvachavhan18@gmail.com

💻 GitHub: https://github.com/atharva18-hue

🔗 LinkedIn: https://www.linkedin.com/in/atharva-chavhan-b5742b259/

---------------------------------------------------

## 📜 License

This project is licensed under the MIT License – see the LICENSE
 file for details.

----------------------------------------------------------------------------









