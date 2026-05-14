# wechat-msg

微信消息自动化工具 - 基于 pyautogui 的 macOS 微信自动发消息工具

## 功能

- 搜索联系人/群聊
- 发送文本消息
- 发送图片
- 循环发送消息（定时任务）

## 依赖

```bash
/opt/miniconda3/bin/pip install pyautogui pyperclip pyperclipimg
```

## 使用方法

```bash
# 发送文本消息
/opt/miniconda3/bin/python3 scripts/wechat_send.py --name "联系人名" --message "消息内容"

# 发送图片
/opt/miniconda3/bin/python3 scripts/wechat_send.py --name "联系人名" --image_path="/path/to/image.png"

# 发送文本+图片
/opt/miniconda3/bin/python3 scripts/wechat_send.py --name "联系人名" --message "消息" --image_path="test.png"
```

## 循环发送

```bash
bash scripts/wechat_loop.sh
```

## 注意事项

- 需要 macOS 系统
- 需要给终端/IDE 开启辅助功能权限
- 微信需要保持登录状态
- 发消息时不要操作鼠标键盘
