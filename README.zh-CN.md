# Unity uGUI Layout Probe

**[下载离线查看器](https://github.com/icekree/unity-ugui-layout-probe/releases/download/v0.2.0/viewer.html)** · 用浏览器直接打开，切换七个原创场景，搜索节点并查看父级路径。橙色虚线表示原始边界，绿线表示祖先裁剪后的范围。也可打开下方命令生成的 summary.json，数据只在本地处理。

![Offline layout inspector](examples/inspector.png)

这是一个**实验性布局分析工具**：用 Python 对明确输入的 Unity uGUI 布局做实验性几何计算，并输出原创 JSON/PNG 演示。陌生开发者无需游戏、IPA/APK、Unity 安装或 Unity 工程即可运行。

作者：[icekree](https://github.com/icekree)。可以从三个入口开始：[运行演示](README.md#run-and-inspect)、[借用标准库几何与手算教程](docs/recttransform-overflow-python.md)、[阅读工程案例](docs/case-study.md)。标准布局与裁剪算法属于已有知识，本项目的贡献是实现、失败处理、原创例子及验证。

```sh
uv run --with-requirements requirements.txt python demo.py
uv run --with-requirements requirements.txt python -m unittest discover -s tests -v
```

先 clone/download 仓库并进入目录，使用 Python 3.12。默认读取 `examples/layouts.json`，写入 `artifacts/demo/<report_id>/` 中的 `summary.json`、编号 PNG 和总览图，终端打印实际目录；支持 `--input` 和 `--output`。不同报告分目录保存，重复同一分析仍保持确定性；写入前拒绝输出文件的符号链接与硬链接。几何核心仅用标准库，演示固定 `Pillow==12.3.0`，使用内置字体。

七种原创场景覆盖边界内、确定越界、旋转与镜像、祖先裁剪、显式运行时不确定、默认隐藏和不支持的 Canvas 模式。默认九个节点中八个成功计算、一个 UNKNOWN。越界场景的手算结果为右侧 15 像素、面积比例 0.75。

## 原创视觉素材

- [可编辑的越界与裁剪示意图（SVG）](examples/recttransform-overflow.svg)并排展示同一个矩形在裁剪前后的状态，父容器与视口等大。
- [七场景总览（PNG）](examples/overview.png)和[分场景图片及结果（ZIP）](https://github.com/icekree/unity-ugui-layout-probe/releases/download/v0.1.1/synthetic-demo.zip)由[原创 JSON 示例](examples/layouts.json)生成。按上方命令运行 `demo.py` 可重新生成。
- [分享封面（PNG）](docs/social-preview.png)附[渲染脚本](tools/render_social_preview.py)。运行 `uv run --python 3.12 --with-requirements requirements.txt python tools/render_social_preview.py` 可重新生成封面。

原创图和 JSON 示例按 [MIT 许可](LICENSE)提供。

**尚未完成与 Unity 原生运行结果的系统性对照。确定性不等于正确性，静态越界不等于运行时缺陷，UNKNOWN 不表示通过。**程序不导入 IPA/APK 或 Unity 工程，不包含游戏素材、扫描器、Atlas、游戏适配器、补丁或安装工具。

A/B/C 仅对已计算的越界节点分诊：A 为输入声明可见且没有不确定因素，B 有显式不确定因素，C 隐藏、禁用、接近透明或预期行为。C 优先于 B。无越界的节点没有标签。无效几何单列 UNKNOWN；有效且完全裁掉的矩形仍计入成功计算。运行时状态由输入声明，不从脚本推断。

[英文首页](README.md)、[格式约定](docs/format.md)、[工程案例](docs/case-study.md)和[归属说明](THIRD_PARTY.md)提供完整边界。工程案例中的私有实测只是作者记录，不是公开可复现证据。

目前没有本项目买家、收入或已验证需求的证据。有限整理的价值在于可审查的实现、手算验证、对未知结果的诚实处理，以及具体复用。欢迎提交原创最小复现、反例和引用；不承诺持续开发，不因 Stars 或收入不足追加开发。

标准库复用示例：在仓库根目录运行 `uv run --python 3.12 python -m examples.reuse_geometry`，无需 Pillow，不写文件。它假定输入几何有效，不能替代完整演示的验证及 UNKNOWN 处理，接口不承诺稳定。

[引用元数据](CITATION.cff)对应v0.2.0 软件发布。使用其他版本请注明实际 tag 或 commit；MIT 复用须保留版权及许可声明，引用不是附加许可条件。可用[反馈表单](https://github.com/icekree/unity-ugui-layout-probe/issues/new?template=feedback.yml)报告具体复现、复用或引用；[中英文分享文案与作品集介绍](docs/share.md)已准备。
