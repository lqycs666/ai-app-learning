# AI 应用开发学习

这是我学习 AI 应用开发的代码记录，包含从「调用大模型」到「搭建 RAG」的完整练习。

## 内容

| 文件 | 说明 |
|---|---|
| `api_test.py` | 调用 DeepSeek API 的基础练习 |
| `emtion.py` | 情绪判断（system 角色） |
| `emtion2.py` | 情绪判断（结构化输出 + 错误处理） |
| `extract.py` | 信息提取 |
| `rage1.py` / `rage2.py` | RAG 练习 |
| `redtxtRAG.py` | 从文件读资料 + RAG |
| `wanzhengRAG.py` | 完整 RAG（embedding + 检索 + 生成） |
| `相似度测试.py` | embedding 余弦相似度测试 |
| `语义检索test.py` | 语义检索练习 |
| `资料.txt` | RAG 用的资料 |

## 技术栈

- Python 3.11
- `requests`
- DeepSeek API（对话生成）
- 智谱 embedding API（文字 → 向量）

## 运行说明

代码里用的是占位符 `"你的智谱key"` / `"你的deepseek key"`，
运行前需要替换成自己的 API key。