# code_saver

简洁说明 — 快速上手

`code_saver` 提供一个轻量的“代码快照”功能，用来把主脚本及其在项目内的本地依赖文件复制到一个快照目录，方便保存实验/训练代码以便复现。

路径结构示例：

```
your_project/
    main.py                # 主脚本
    module_a.py            # 本地模块
    package_b/             # 本地包
        __init__.py
        submodule_b1.py
    code_saver/            # code_saver 包
        __init__.py
        code_saver.py      # 主要功能实现
```

示例脚本：`code_saver/example.py`

快速运行（在`your_project`目录执行）：

```bash
python code_saver/example.py
```

运行效果：
- 脚本会调用 `save_code_snapshot`，并将快照保存到 `your_project/tmp/`（参考当前 `example.py` 中的 `save_dir` 配置）。
- 控制台会打印出快照所在路径以及快照内的文件列表，便于验证。

若想在代码中直接使用：

```python
from code_saver.code_saver import save_code_snapshot
save_code_snapshot(main_script='main.py', project_dir_path='your_project', save_dir='snapshots')
```

备注与限制
- 通过静态 AST 分析与 importlib 定位依赖，无法百分百覆盖所有动态导入或运行时生成的模块。
- 默认只会复制位于 `project_dir_path` 下的文件；第三方库不会被打包进快照。
