#!/bin/bash

export TAPO="tapo_email,tapo_password,tapo_device_ip;"
export HTTP_IP=0.0.0.0
export HTTP_PORT=80

uvicorn main:app --reload
