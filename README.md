# Introduction
Small web application to control tapo smart plug devices.  
FastAPI serves a web UI and has a backend to control the devices through `https://pypi.org/project/tapo/`  
  
Once the smart plug is registered, it can be used without internet connection, just form the local lan. The machine running the WebUI still needs internet for authentication with TAPO.

![alt text](image.png)

# Quick Start

1. Setup device configuration. TAPO is a list of devices separated by ';'.  
Edit `.env`
```yml
TAPO=tapo_email,tapo_password,tapo_device_ip;
```
2. `docker compose up -d --build` # build and deploy web server
3. `docker compose down` # stop web server
