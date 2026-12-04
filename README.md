# Claude Code Desktop Controller · CAD prototype A01

<p align="center">
  <img src="layout.png" alt="Claude desk controller, assembly A01 render (temporary preview)">
  <br>
  <sub>CAD design assisted by <a href="https://app.happycad.ai">HappyCAD</a></sub>
</p>

> 暂用渲染图：打印结构件 + 简化的设备外形，屏幕界面仅为示意，未画线缆和紧固件。实物照片待补。

A 3D-printable desktop dock that holds a three-key Bluetooth keypad, a rotary encoder, a Waveshare ESP32-C6 2.16" AMOLED touch display and a DJI Mic Mini receiver/transmitter, as a physical controller for Claude Code. Parametric CadQuery source, STEP/STL exports, a fit-test kit, and a Chinese explainer of the CAD files.

一套给 Claude Code 用的桌面硬件控制器安装座（试装原型 A01）：三键蓝牙键盘、旋钮、Waveshare 2.16 寸触屏和 DJI Mic Mini 的可拆卸底座。包含参数化 CadQuery 源码、STEP/STL 导出、配合试片，以及 CAD 文件讲解。

## 目录

| 路径 | 内容 |
|---|---|
| `CAD文件讲解.html` | CAD 文件讲解（自包含页面，浏览器直接打开，含 3D 预览） |
| `控制器 CAD 导读.pdf` | 同一讲解的 PDF 版 |
| `layout.png` · `controller.step` | 装配示意图和带颜色的整机装配 |
| `claude_dock/` | 主交付包：`source/` 参数源（Python 3.12 + `cadquery==2.6.1`），`parts/` 各零件 STEP，`print/` 需打印的 STL，`assembly/` XCAF 装配，`BOM.csv`，以及 [README](claude_dock/README.md)、[VERIFICATION](claude_dock/VERIFICATION.md)、[CREDITS](claude_dock/CREDITS.md) |
| `A01_fit_samples/` | 三个小配合试片（键盘框、屏架、麦克风夹舌），先打这些验证尺寸，见 `试配说明.txt` |

## 快速开始

1. 打开 `CAD文件讲解.html` 了解每个文件和零件。
2. 先打印 `A01_fit_samples/parts/*.stl` 试配，再打印 `claude_dock/print/*.stl`。打印参数和装配顺序见 [claude_dock/README.md](claude_dock/README.md)。
3. 修改尺寸：编辑 `claude_dock/source/` 后运行 `python source/exporter.py` 重新生成 STEP/STL。

`ref_*` 开头的零件是外购件的尺寸参考体，不要打印。所有几何都是为本原型自建的，没有转发厂商 CAD；厂商名称只用于标识配合件（见 CREDITS）。原型尚未实打验证，实物放行条件见 `claude_dock/README.md`。
