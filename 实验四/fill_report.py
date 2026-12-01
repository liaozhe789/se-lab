# -*- coding: utf-8 -*-
"""填充实验四报告正文（软件体系结构设计 / 界面设计 / 详细设计）。"""
import os, copy
import docx
from docx.oxml.ns import qn
from docx.shared import Cm, Pt
from docx.enum.text import WD_ALIGN_PARAGRAPH, WD_BREAK
from docx.text.paragraph import Paragraph

BASE = r"C:\Users\qiyong\Desktop\实验报告\软件工程"
DOC = os.path.join(BASE, "240531142祁勇-实验四.docx")
DIA = os.path.join(BASE, "se-lab", "实验四", "diagrams")

d = docx.Document(DOC)
t = d.tables[0]


def set_cell(cell, text):
    p = cell.paragraphs[0]
    if p.runs:
        p.runs[0].text = text
        for r in p.runs[1:]:
            r.text = ""
    else:
        p.add_run(text)


def reset(cell, keep=1):
    for p in cell.paragraphs[keep:]:
        p._p.getparent().remove(p._p)


def body(cell, text, tpl, no_num=False, keep_next=False):
    newp = copy.deepcopy(tpl._p)
    for r in newp.findall(qn("w:r")):
        newp.remove(r)
    if no_num:
        pPr = newp.find(qn("w:pPr"))
        if pPr is not None:
            for np_ in pPr.findall(qn("w:numPr")):
                pPr.remove(np_)
    cell._tc.append(newp)
    p = Paragraph(newp, cell)
    run = p.add_run(text)
    if tpl.runs:
        tpl_r = tpl.runs[0]._element
        rPr = tpl_r.find(qn("w:rPr"))
        if rPr is not None:
            run._element.insert(0, copy.deepcopy(rPr))
    if keep_next:
        p.paragraph_format.keep_with_next = True
        p.paragraph_format.keep_together = True
    return p


def pic(cell, name, width_cm, caption):
    p = cell.add_paragraph()
    p.alignment = WD_ALIGN_PARAGRAPH.CENTER
    p.paragraph_format.first_line_indent = Pt(0)
    p.paragraph_format.space_before = Pt(4)
    p.paragraph_format.space_after = Pt(2)
    p.add_run().add_picture(os.path.join(DIA, name), width=Cm(width_cm))
    c = cell.add_paragraph()
    c.alignment = WD_ALIGN_PARAGRAPH.CENTER
    c.paragraph_format.first_line_indent = Pt(0)
    c.paragraph_format.space_after = Pt(6)
    r = c.add_run(caption)
    r.font.name = "宋体"
    r.font.size = Pt(10.5)
    r._element.rPr.rFonts.set(qn("w:eastAsia"), "宋体")


def page_break(cell):
    brk = cell.add_paragraph()
    brk.paragraph_format.first_line_indent = Pt(0)
    brk.paragraph_format.space_before = Pt(0)
    brk.paragraph_format.space_after = Pt(0)
    brk.add_run().add_break(WD_BREAK.PAGE)


# ---------- 封面 ----------
set_cell(t.rows[1].cells[1], "空巢老人看护软件设计")
set_cell(t.rows[2].cells[1], "4")
set_cell(t.rows[2].cells[3], "设计性")
set_cell(t.rows[3].cells[1], "王春波")
set_cell(t.rows[3].cells[3], "南实训409")
set_cell(t.rows[3].cells[5], "2026年12月1日")


def find_row(title):
    for r in t.rows:
        for p in r.cells[0].paragraphs:
            if p.text.strip().startswith(title):
                return r
    raise KeyError(title)


R_PURPOSE = find_row("实验目的")
R_ENV = find_row("实验环境")
R_CONTENT = find_row("实验内容")
R_RESULT = find_row("实验结果")
R_SUMMARY = find_row("实验心得")
R_SCORE = find_row("实验成绩")

BODY_TPL = R_PURPOSE.cells[0].paragraphs[1]

# ---------- 一、实验目的和要求 ----------
c = R_PURPOSE.cells[0]
reset(c, keep=1)
body(c, "（1）掌握分层风格的体系结构设计方法，能画出层次图并说明各层的职责。", BODY_TPL)
body(c, "（2）掌握手机端用户界面的设计方法，能用顺序图和类图表达界面之间的跳转关系。", BODY_TPL)
body(c, "（3）掌握详细设计方法，能基于需求阶段的用例交互模型，为关键用例给出可实现的交互方案。", BODY_TPL)

# ---------- 二、实验环境 ----------
c = R_ENV.cells[0]
reset(c, keep=1)
body(c, "Windows 11 专业版；Python 3.13；PlantUML 1.2024.7（JDK 25 运行）；matplotlib 3.10；"
        "Git 2.55.0；远程仓库 GitHub se-lab。", BODY_TPL, no_num=True)

# ---------- 三、实验内容与过程 ----------
c = R_CONTENT.cells[0]
HEAD_TPL = c.paragraphs[1]
reset(c, keep=1)
body(c, "（1）体系结构设计。基于需求分析确定系统的层次划分，绘制层次结构图，说明各层职责与层间关系。", BODY_TPL)
body(c, "（2）用户界面设计。描述手机端各界面的布局与交互，用顺序图和类图表达界面的跳转关系。", BODY_TPL)
body(c, "（3）详细设计。为用户登录、系统设置、监视老人状况三个用例设计实现方案，绘制顺序图。", BODY_TPL)
body(c, "（一）体系结构设计", HEAD_TPL)
body(c, "沿用需求分析得到的六个功能模块，按分层风格划成四层。表示层是手机端的六个界面，只做展示和收集输入；"
        "业务逻辑层由六个服务组成，承担登录鉴权、状态监控、指令下发这些业务规则；数据访问层按数据主体拆成四组，"
        "封装各自的读写；数据与设备层放业务数据库、会话缓存和设备网关。依赖自上而下单向，表示层不直接访问数据库。", BODY_TPL)
body(c, "（二）用户界面设计", HEAD_TPL)
body(c, "手机端六个界面。引导界面显示品牌与加载进度，两秒后自动进入登录界面；登录界面只有账号、密码两个输入框"
        "和一个登录按钮，出错时在按钮上方提示；监视老人状况界面是主界面，上方视频区、中间状态卡片、底部四个入口；"
        "控制机器人界面用方向摇杆和速度滑块下发移动指令；与老人交互界面是全屏视频加语音切换；"
        "系统设置界面按分组列出提醒时间、告警阈值等设置项。", BODY_TPL)
body(c, "跳转关系用顺序图表达：启动后引导界面经导航控制器跳登录，登录成功进入监视界面；从监视界面可以切到控制、"
        "通话、设置三个子界面，返回统一走导航控制器的页面栈。类图把六个界面建成边界类，导航控制器是控制类，"
        "用户、机器人、设置项是实体类，边界类与实体类之间只经控制器传递数据。", BODY_TPL)
body(c, "（三）详细设计", HEAD_TPL)
body(c, "用户登录。界面先做非空与格式校验，控制器把凭据交给鉴权服务，服务按账号查库、比对密码哈希。"
        "失败时返回错误码并累计次数，连续五次锁定十分钟；通过则签发令牌写入会话缓存，界面按角色进入首页。", BODY_TPL)
body(c, "系统设置。进入页面先读配置回填控件，保存时校验取值范围和项间依赖，通过后写库并同步本地缓存，"
        "不通过则把出错字段标红。", BODY_TPL)
body(c, "监视老人状况。界面订阅老人状态，服务经设备网关注册数据流，机器人按周期上报心率与位置；"
        "服务每五秒落一条监测记录并判定越界，正常则刷新卡片，越界则生成紧急警报、弹横幅并提示家属；"
        "点一键通话后由网关下发指令建立视频会话。", BODY_TPL)

# ---------- 四、实验结果与分析 ----------
c = R_RESULT.cells[0]
reset(c, keep=1)
body(c, "（1）体系结构层次图。四层、十九个组件，层间依赖单向，见图 1。", BODY_TPL, keep_next=True)
pic(c, "01_体系结构_层次图.png", 14.0, "图 1  空巢老人看护软件体系结构层次图")
page_break(c)
body(c, "（2）界面跳转顺序图。六个界面、一条主流程、两组分支，见图 2。", BODY_TPL, keep_next=True)
pic(c, "02_界面跳转顺序图.png", 11.5, "图 2  用户界面跳转顺序图")
body(c, "跳转设计的要点是返回路径统一。六个界面里只有监视界面有多个出口，其余都是单入单出，所以页面栈由导航控制器"
        "统一维护，各界面不需要知道返回目标是谁。登录后的分流放在控制器里做，家属、医生、管理员进入同一个监视界面，"
        "可见的卡片按角色裁剪，避免为每个角色复制一套页面。底部四个入口做成常驻导航栏，切换时只替换内容区，"
        "页面实例复用，返回时按栈弹出，比每次重建页面省事。", BODY_TPL)
page_break(c)
body(c, "（3）界面类图。十个类，其中六个边界类、一个控制类、三个实体类，见图 3。", BODY_TPL, keep_next=True)
pic(c, "03_界面类图.png", 15.4, "图 3  用户界面跳转类图")
body(c, "边界类只声明操作、不存业务数据，属性都是控件；界面要显示的老人状态、机器人电量都通过控制器从实体类取。"
        "这样调整界面布局时改的是边界类，业务规则不受影响。导航控制器持有用户对象和页面栈，是唯一的跳转入口，"
        "界面之间的耦合因此降到最低。实体类只暴露查询方法，修改一律走控制器，界面拿不到写数据的入口。", BODY_TPL)
page_break(c)
body(c, "（4）用户登录用例。四层职责分离，成功与失败两条路径都完整，见图 4。", BODY_TPL, keep_next=True)
pic(c, "04_顺序图_用户登录.png", 8.8, "图 4  用户登录用例实现顺序图")
body(c, "（5）系统设置用例。读与写两个阶段分开，写入前完成校验，见图 5。", BODY_TPL, keep_next=True)
pic(c, "05_顺序图_系统设置.png", 8.4, "图 5  系统设置用例实现顺序图")
page_break(c)
body(c, "（6）监视老人状况用例。订阅加周期刷新构成主循环，越界分支串起警报，见图 6。", BODY_TPL, keep_next=True)
pic(c, "06_顺序图_监视老人状况.png", 8.0, "图 6  监视老人状况用例实现顺序图")
body(c, "三部分设计能对上：表示层的六个组件就是类图里的六个边界类，业务逻辑层的六个服务对应详细设计中出现的控制器"
        "与服务对象，数据访问层的四组与顺序图里的四个数据访问对象一一对应。六个界面在跳转顺序图和类图中都出现，"
        "没有孤立界面。", BODY_TPL)

# ---------- 五、实验心得 ----------
c = R_SUMMARY.cells[0]
reset(c, keep=1)
body(c, "分层时一开始把机器人控制整个塞进业务逻辑层，画出来发现摇杆界面要直接调设备网关，跨了两层。后来把指令下发"
        "留在业务层、协议转换下放到设备网关，依赖才变成单向。", BODY_TPL)
body(c, "界面类图比预想的难画。第一版每个界面都连到导航控制器，还画了反向的返回箭头，线在中间缠成一团。改成只画"
        "主跳转链、返回用一条说明带过，读起来清楚很多。类图不是连线越多越完整。", BODY_TPL)

# ---------- 成绩行收紧 ----------
for p in R_SCORE.cells[0].paragraphs[1:]:
    if not p.text.strip():
        p.paragraph_format.space_before = Pt(0)
        p.paragraph_format.space_after = Pt(0)
empties = [p for p in R_SCORE.cells[0].paragraphs[1:] if not p.text.strip()]
if len(empties) > 2:
    empties[0]._p.getparent().remove(empties[0]._p)

d.save(DOC)
print("saved", DOC)
