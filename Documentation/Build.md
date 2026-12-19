# v1.3　重建与验收

本版由 Blender 4.5.18 LTS 和 4.3.2 分别生成。主工程与 GLB 都可直接使用。需要重新生成时，先复制整个目录到新的版本目录，在副本的根目录操作。生成器会覆盖同名文件。不要在保留手工修改的工程上原地重建。

## 源文件

| 文件 | 作用 |
|---|---|
| Scripts/profiles.csv、catalog.py | 资料库航空条目、变体映射、涂层分组、来源、其余外观估形 |
| geometry.py、missiles.py、stores.py | 轴向曲面、截面翼面、分组与旋转实例、外露组件。每次创建型号都重新分配网格。|
| exhibit.py、special.py、livery.py、guide.py | 新增外观和展示参数、模型分件、原创标识、图录与海报 |
| paint.py、weather.py、finishes.py | 生成底色、粗糙度、切线法线、标识图。固定噪声种子。|
| build.py、studio.py、compact.py | 主工程、组件库、材质库、GLB、三个独立展示场景和影棚 |
| render.py、shots.py、media.py、encode.py | 独立静帧、转台与推近镜头、字幕及视频编码 |
| audit.py、publish.py | 重新打开工程并检查资产，建立预览、清单和对照图 |

## 在副本里运行

以下 PowerShell 示例假定 blender 指向 4.5.18，Python 3 有 Pillow、NumPy 和 OpenCV（opencv-python）。保持现有 Textures 可跳过绘图。标题渲染使用 Windows 自带的微软雅黑、黑体、Consolas 和 Bahnschrift。运行视频流程前，为 AS_CACHE 选择一个新的临时目录。分镜文件为静态美术展示，未将动画写入资产。

```powershell
$env:AS_CACHE = Join-Path $PWD 'ReviewCache'
New-Item -ItemType Directory -Path $env:AS_CACHE -Force
python -B Scripts/weather.py
python -B Scripts/paint.py
python -B Scripts/livery.py
blender -b --factory-startup --python-exit-code 1 -P Scripts/build.py
blender -b --factory-startup --python-exit-code 1 -P Scripts/render.py -- stills
python -B Scripts/media.py thumbs
blender -b --factory-startup --python-exit-code 1 -P Scripts/build.py
blender -b --factory-startup --python-exit-code 1 -P Scripts/audit.py
blender -b --factory-startup --python-exit-code 1 -P Scripts/render.py -- movie
python -B Scripts/media.py movie refresh
python -B Scripts/plates.py
blender -b --factory-startup --python-exit-code 1 -P Scripts/encode.py
```

第二次 build 把新缩略图写进资产元数据。使用 Blender 4.3.2 重建兼容主工程时，先设置 `$env:AS_SKIP_GLB='1'`，用 4.3.2 的二进制文件执行 build.py 和 audit.py，结束后用 `Remove-Item Env:AS_SKIP_GLB` 清除当前进程的开关。4.3 分支只制作兼容主工程。材质和组件单独库使用 4.5。

发布脚本使用 Documentation/glTF.json 的三角面统计。若更新几何，先用 Khronos glTF Validator 逐件重新统计，在工作副本更新该表，再运行 `python -B Scripts/publish.py` 和 `python -B Scripts/guide.py`。若增加新型号，同步维护 publish.py 的显示描述。离线网页载入本地 Viewer 目录，模型几何保持原样，仅把预览贴图缩至1536 × 768 以内。程序、贴图和预览更新后需重新生成版本摘要。

想单独更新特种系列时，执行 livery.py 后设置 `$env:AS_KEEP_BASE=1`，再运行 build.py，可略过原有 36 个 GLB 的导出。调用 render.py 时在 stills 后添加 PL-4T KD-6T HT-2 HH-3T PL-4T_Blue。media.py 使用 thumbs special 参数。更新缩略图后重建两版主工程，运行审计和 glTF 统计。publish.py 使用 special 参数，最后运行 guide.py。该流程保留原库独立文件，但会重新生成主工程及共用库。

## 1.3 的材质与检查

- 主体和 KD-6T 翼面共 22 组底色、粗糙度、法线、磨损蒙版及独立标识。分件贴图 28 组，独立底色和粗糙度。表面旧化由固定种子生成，触及漆层、裸露金属、布料时分别计算。光学窗保持高光。共享分件会复用纹理，近看同一型号的对称件可能出现相同的划痕。
- 处理顺序为标识褪色、色差与接缝积灰、底漆及深色露底、划痕、反光和凹凸。各图都已烘焙，直接编辑源贴图时应同步更新 Blender 内嵌副本并重新导出。Wear 与 Markings 为源文件，最终可调用材质引用合成图。主工程中的名称和分类用于检索。
- 两个主工程各含 41 项、3 个场景和 122 张已打包图像。组件库 70 项，材质库 54 项。GlTF 导出时暂时三角化多边形，随后移除缺少法线纹理的分件上多余的切线数据。41 个 GLB 均无外链，Khronos 验证没有错误或警告，部分纹理的非二次幂尺寸为信息提示。
- 41 幅正面斜视图和 5 幅后侧透明图的分辨率为 2400 × 1200。离线图册检查涵盖分类、搜索、九件三维预览和 390 像素宽的移动布局。近景片为 18 秒、24 fps、1920 × 1080。局部镜头特意裁切。plates.py 读取短片帧生成材质细节图，另读取资产库上一级的 AeroStores_v1.2.zip 制作原涂装对照。缺少旧版时保留现有对照图。
- 在未修改的解压目录执行 `python -B Scripts/verify.py` 可核对文件清单，清单不含自身及 Python 缓存。
