# AeroStores 1.3　｜　航空外挂资产库

[离线图册与三维预览](index.html)　·　[系列对照图](Renders/Overview.jpg)　·　[库存旧化近景短片](Renders/AeroStores.mp4)　·　[逐项清单](Documentation/Inventory.csv)

本库供三维美术、静帧和动画使用。所有资产独立于飞机。两份主工程均有 41 个可追加的资产集合，另附 70 个可复用组件、54 种材质和 41 个独立 GLB。

## 1.3　库存旧化

[近景细节](Renders/Details.jpg)　·　[新旧对照](Renders/Revision.jpg)　·　[全库缩略图](Renders/Inventory.jpg)

41 项资产均使用库存旧化材质。载入前先确认目标工程没有同名旧材质。需要并存时用追加方式导入集合，保留 Blender 自动创建的材质副本。查看贴图建议使用材质预览或渲染模式。

四款架空外观及教练色去掉中文型号、样件字样与方框印章，保留小号虚构数字。垂尾去掉红色大号数字。其他型号去掉了大号型号字，训练和试验色保留。图册里的中文名称用于检索。素材仅表现储存和周转后的假想外观，不对应实际库存或真实编号。

## 中式特种系列

[设计图录](Special.html)　·　[新旧对照](Renders/Revision.jpg)　·　[照片来源与改动](Documentation/Exhibit_sources.csv)　·　[后侧视图](Renders/Reverse/)

![四型外观](Renders/Special.jpg)

| 旧编号 | 设计档案 | 类别 | 外观来源与设计 | 独立文件 |
|---|---|---|---|---|
| XA-16 | [PL-4T 霹雳四号特型](Documentation/PL-4T.md) | 特殊空空武器 | 历史改型型。取霹雳四号的中翼与红环，重做比例及尾翼。 | [GLB](Exports/PL-4T.glb) |
| XG-42 | [KD-6T 空地六号特型](Documentation/KD-6T.md) | 核对地导弹 | 原创架空型。参考早期 139 号机的绿色头罩和红色折线。 | [GLB](Exports/KD-6T.glb) |
| XB-07 | [HT-2 航特二号](Documentation/HT-2.md) | 核航空炸弹 | 原创架空型。取后期迷彩色，配苏式环箍尾段。 | [GLB](Exports/HT-2.glb) |
| XR-24 | [HH-3T 航火三号特型](Documentation/HH-3T.md) | 核火箭弹 | 原创架空型。取霹雳二号照片的红帽与深色环带，短翼参考 S-24B。 | [GLB](Exports/HH-3T.glb) |
| XA-16_Night | [PL-4T 教练色](Documentation/PL-4T_Blue.md) | 霹雳四号特型的变体 | 天蓝色外观取材霹雳五号 E 型照片，独立网格及贴图。 | [GLB](Exports/PL-4T_Blue.glb) |

以上型号、参数、标识和故事均属虚构。“航特”和“航火”为项目简称，T 在本辑中代表特型。这里只制作非功能性外观。机体照片仅供配色参考，无飞机改动。视频包含四个主型号、重型挂梁及 PL-12 的六段材质近景。

**版本迁移**　1.3 保持 1.2 的资产编号和原始分件，清洁版保存在独立的 1.2 压缩包中。1.2 在同一工程中用新集合取代 1.1 的五个外观。旧版项目引用需按上表更新集合名或文件路径。原版模型和旧贴图保留在 1.1 独立归档。Revision.jpg 用于版本对照，基于两个版本的独立渲染合成，不随模型自动更新。

## 如何取用

| 需要 | 文件与操作 |
|---|---|
| 浏览、筛选和旋转 | 解压全部文件，双击 [index.html](index.html)。使用新版 Edge / Chrome。三维预览需要 WebGL 2 和 DecompressionStream，使用压缩预览贴图。点击图片查看原尺寸 PNG。|
| Blender 4.5 LTS | 打开 [AeroStores.blend](Modeling/AeroStores.blend)。默认场景 03 为新增五个外观，切换到 01 查看六系列对照，02 查看原有 36 个资产。场景使用集合实例。|
| Blender 4.3.2 | 使用 [AeroStores_43.blend](Modeling/AeroStores_43.blend)。由 4.3.2 原生生成，避免低版本回存 4.5 文件。|
| 单独编辑一个型号 | 在空白工程中选择「文件 → 追加」，进入对应主工程的 Collection，选取例如 AS_PL-5E、AS_PL-8B 或 AS_PL-12。关闭“实例化集合”即可直接编辑子网格。也可把 Modeling 设为资产库。|
| 跨软件或引擎调用 | 从 [Exports](Exports/) 取同名 GLB。每个文件只有一个资产根节点，按 glTF 约定转为 Y 向上。没有相机、灯光、动画或外链。|
| 更换局部分件 | 在 Blender 4.5 中从 [Components.blend](Modeling/Components.blend) 的 Collection 追加 Part_ 开头的分件。详见[分件表](Documentation/Components.txt)。|
| 调整外观 | [材质库](Materials/AS_Materials.blend) 可在 Blender 4.5 中按 Material 追加。[Textures](Textures/) 含 21 套主体图，另有 KD-6T 翼面图，每套包括底色、粗糙度、切线法线、磨损蒙版与透明标识。|
| 渲染图 | [Isolated](Renders/Isolated/) 下每项一张 2400 × 1200 透明 PNG。各图为独立取景。短片采用 6 个镜头，1920 × 1080、24 fps、H.264、无声。|

## 1.0 原库范围和依据

![六组代表外观](Renders/Overview.jpg)

| 组别 | 内容 | 还原边界 |
|---|---|---|
| 15 个航空型号条目 | PL-2 / 2A / 2B、PL-4A / 4B、PL-5A / 5B / 5C / 5E / 5EII、PL-8A / 8B、PL-11、PL-12、SD-10A | 覆盖 weapons.csv 全部航空行。PL-2 系列、5B/C、5E/EII 等沿用共同轮廓。SD-10A 沿用 PL-12 基线。保护帽和色带仅表明展示状态。|
| 4 个外观变体 | PL-5E_Blue、PL-8_Trainer、PL-12_Blue、PL-8A_Clear | 蓝色训练涂装、简化训练外形或无保护罩的窗口。PL-8 训练型按 S23 的文字省去前鸭翼和翼尖滚轮。|
| 2 个未定型试验外挂 | Trial_Red、Trial_Blue | 参考 S14 裁切图的红白、蓝白轮廓，借用两种同族近距弹作为美术基形，色块与翼形为推测。|
| 5 个其他外观 | FYC1400、KZ900_Study、Bomb_250_Class、RocketPod_Study、Type23-3_Muzzle | 副油箱和外露双管罩按照片估形，双管罩来自歼-8II ACT 同族参考。KZ900 缺清晰实物图，炸弹及火箭只查到类别。这三件均为草模。|
| 10 个独立组件 | 轻型、高型、重型及油箱挂梁，炸弹挂架、吊舱转接件，三种导轨，红色保险飘带 | 挂梁、导轨、止摆块和检修盖以可见外形为限。炸弹挂架与吊舱转接件为类别草模。无飞机专用接口。|

**外形精度。** PL-4 为历史试验项目，4B 头窗及 PL-5A 头罩属于推定。PL-4 和 PL-12 系列翼展沿用表中估值。局部分段、翼型厚度、尾喷口内凹、紧固件、标识位置及使用痕迹按图像密度近似。可见光学窗用高光材质表现。批号为虚构数字，细小模板字采用不可读笔画。未复刻具体序列号。其他外挂的尺度、结构及接口均为美术估值。不可用作测绘、制造、挂载兼容性或史实认定依据。

**未纳入。** PL-8H 为舰用。PL-7、PL-9C 等仅见于报告参考段落，缺少本库独立建模资料。未加入飞机、挂点、机身开口、组合、发射或飞行逻辑。23-3 仅含外露双管罩。

## 编辑与复用

- 单位为米。原生资产头部沿 −X，上方 +Z。弹体根对象位于纵轴中点。每项保留 asset_id、family、reference 和 evidence 属性。展台的旋转与排布只影响示例场景。
- 主工程内各型号的网格数据互相独立。同一型号周向重复件共享网格。修改单片翼之前可用「物体 → 关系 → 建立单用户 → 物体与数据」。外观材质跨型号共用，改色前先点材质旁的用户数创建独立副本。单独改标识时也应复制图像及贴图目录。
- 组件库按 Body、Nose、Canard / Midwing、Tail、Exhaust、Fittings 分组。新增外观另含 Trim、Endcap、Tailcone、Wing、Fin、Hoop 等分组。部件原点在局部前端的纵轴上，根对象 original_offset_x 记录原型号中的 X 偏移。编辑衍生型时先追加副本，保留原始集合。GLB 可直接单独分发。
- 纹理使用 UVMap。BaseColor 按 sRGB 读取，Roughness 和 Normal 使用非颜色数据。Markings 是独立的 RGBA 编辑层，成品底色已包含图案，勿重复叠加。KD-6T 另有翼面底色和标识图。另有 28 组 Parts 分件底色和粗糙度图。光学窗保留原有高光。Wear 是灰度磨损蒙版，白色为主要受损区，已参与合成。重新生成时可在 weather.py 的 finish 中调整 strength，改动后重建工程。贴图源文件与可调用资产均可独立保存。

## 资料、版本和检验

采用 DeepSeek 资料库的 Research_Report.md、Weapons、Pylons、Gun、Aircraft_Loadouts 及图片索引。见 [51 张图的路径与摘要](Documentation/Reference_images.csv)、[原资料出处](Documentation/Sources.csv)、[建模输入表](Scripts/profiles.csv)。[史实参考图库与研究笔记](Research/README.md)保留来源编号及图注，第三方图片仅供内部参考。清单中的“资料复原 / 外形估计 / 类别草模”表示美术参考充分程度，与平台挂载史实分开。

工程基线为本机 Git 副本 J8F_Project 的 93c1043 与 J7FS_Project 的 c1198e6。前者为歼-8F。未核对远端最新提交，未写入原仓库。离线引擎沿用 J8F_Project 中的 Three.js r180，本地附带 [MIT 许可](Viewer/Three_LICENSE.txt)。

[重建与验收](Documentation/Build.md)　·　[4.5 检查](Documentation/audit.json)　·　[4.3 检查](Documentation/audit_43.json)　·　[GLB 检查](Documentation/glTF.json)　·　[文件摘要](SHA256SUMS.txt)

