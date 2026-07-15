---
name: batch_cpplint_checker
description: 由人工智能驱动的C++代码风格检查系统。该系统可自动化扫描本地项目或git待提交的变更，对C++、C源代码文件（.cpp / .cc / .c / .h / .hpp）进行全面的代码风格合规检查，支持自动修正ERROR级别的错误代码，并生成结构化的HTML格式检查报告，包含问题分类、位置定位与修复建议。当用户输入/cpplint_checker或由/cpplint_checker开头的相关命令时，启用本系统。
---

# cpplint代码质量管理

## 使用方式：

### 格式1：
```
/cpplint_checker 
```


## 执行流程(由Claude自动编排)
SKILL.md 作为主入口负责流程编排，各python模块提供独立功能

> **重要约束**
> - 运行过程中**不得修改** skill 内部的任何 '.py' 文件
> - 运行过程中**不得新生成** 任何 '.py' 文件
> - 所有 python 模块均为只读模式

> - 生成的临时文件(txt文件、ini配置文件、JSON配置文件等)必须存放到**当前工程目录下的 '.claude' 文件夹**中
> - 例如: './.claude/cpplint_checker_<project>.txt'、'./.claude/cpplint_checker_diff.ini'、'./.claude/cpplint_checker_level.json'
> - **禁止**将临时文件生成到 skill 目录('./claude/skills/cpplint_checker/')中

### Step1: 解析参数