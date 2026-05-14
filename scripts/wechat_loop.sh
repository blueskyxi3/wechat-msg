#!/bin/bash
SCRIPT="/opt/miniconda3/bin/python3 /Users/zouw/.hermes/skills/social-media/wechat/scripts/wechat_send.py --name \"Laughing\" --message \"这是laughing你要求的哦，你每隔一分钟给你发一条消息，要不要停？\""
while true; do
  eval $SCRIPT
  sleep 60
done
