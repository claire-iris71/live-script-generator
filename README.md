# 直播带货脚本生成器
基于 Flask + DeepSeek API 的直播脚本生成 Web 工具，支持流式输出 Markdown 话术脚本。

## 功能
- 自定义产品、人群、时长、补充需求
- 多套提示词模板，支持自定义保存模板
- 流式实时返回脚本，预览 / Markdown源码 / 在线编辑
- 复制、导出 Markdown、导出 PDF、打印
- 本地浏览器存储历史记录
- API Key 在后端环境变量管理，前端不泄露密钥

## 技术栈
- Python + Flask
- DeepSeek API（OpenAI 兼容接口）
- 原生 HTML / JavaScript，Marked 渲染
- python-dotenv 管理环境变量

## 运行
1. 克隆项目
2. 创建虚拟环境，安装依赖
```bash
python -m venv .venv
# windows
.venv\Scripts\activate
pip install -r requirements.txt
