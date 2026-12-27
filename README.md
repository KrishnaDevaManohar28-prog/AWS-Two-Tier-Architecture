# AWS Two-Tier Architecture – Flask Web Application

A beginner-friendly AWS deployment project using an Ubuntu EC2 instance, Python Flask, Gunicorn, and Nginx.

> **Architecture note:** This repository contains a simple EC2-hosted web application with Nginx acting as a reverse proxy to Flask/Gunicorn. It does not include a separate database tier, RDS, or S3.

## Project overview

- **Cloud:** AWS (Region used during deployment: `us-east-1`)
- **Compute:** Amazon EC2 – Ubuntu 24.04, `t3.micro`
- **Networking:** Custom VPC, public and private subnets, Internet Gateway, route tables
- **Application:** Python Flask
- **WSGI server:** Gunicorn
- **Web server / reverse proxy:** Nginx
- **Health endpoint:** `/health`

## Architecture

```text
Internet / Web Browser
        |
        | HTTP :80
        v
AWS Internet Gateway
        |
        v
Public subnet (10.0.1.0/24)
        |
        v
EC2 Ubuntu instance
        |
        v
Nginx :80
        |
        | proxy to 127.0.0.1:5000
        v
Gunicorn + Flask
```

The VPC also contains private subnets (`10.0.2.0/24` and `10.0.3.0/24`) with a private route table. They are not hosting a database tier in this version of the project.

## Repository structure

```text
AWS-Two-Tier-Architecture/
├── app.py
├── requirements.txt
├── README.md
├── .gitignore
├── deployment/
│   ├── nginx-default.conf
│   └── two-tier-app.service
└── screenshots/
    └── README.md
```

## Run locally

Requires Python 3.

```bash
python3 -m venv venv
source venv/bin/activate
pip install -r requirements.txt
python app.py
```

Open `http://127.0.0.1:5000`.

Test the health endpoint:

```bash
curl http://127.0.0.1:5000/health
```

Expected response:

```json
{"status":"healthy"}
```

## EC2 deployment summary

1. Create a VPC and subnets.
2. Attach an Internet Gateway and configure the public route table.
3. Launch Ubuntu EC2 in the public subnet and associate the web security group.
4. Install Python, `python3-venv`, Git, and Nginx.
5. Create the project directory and virtual environment.
6. Install dependencies from `requirements.txt`.
7. Configure Nginx using `deployment/nginx-default.conf`.
8. For persistent operation, install Gunicorn and configure the systemd service using `deployment/two-tier-app.service`.
9. Open the EC2 public IPv4 address in a browser.

### Important security notes

- Allow inbound HTTP (TCP 80) from the intended audience.
- Restrict SSH (TCP 22) to your own trusted IP or use a managed connection method such as EC2 Instance Connect / Systems Manager.
- Do not expose Flask/Gunicorn port 5000 publicly; it should bind to `127.0.0.1`.
- Do not commit private keys, passwords, AWS credentials, `.env` files, or other secrets.


## 📸 Project Screenshots

### 1. AWS VPC
![VPC](screenshots/01-vpc.png)

### 2. Subnets
![Subnets](screenshots/02-subnets.png)

### 3. Internet Gateway
![Internet Gateway](screenshots/03-internet-gateway.png)

### 4. Route Tables
![Route Tables](screenshots/04-route-tables.png)

### 5. Security Groups
![Security Groups](screenshots/05-security-groups.png)

### 6. EC2 Instance
![EC2 Instance](screenshots/06-ec2-instance.png)

### 7. Terminal Setup
![Terminal Setup](screenshots/07-terminal-setup.png)

### 8. Flask Application Terminal
![Flask Terminal](screenshots/08-terminal-flask.png)

### 9. Deployed Website
![Deployed Website](screenshots/09-website.png)


## License

Choose a license before making the repository public (for example, MIT).
