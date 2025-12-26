import streamlit as st
from datetime import date
import pandas as pd
import numpy as np

# 页面配置
st.set_page_config(page_title="功能展示中心", layout="wide", page_icon="💻")

# ==================== 定义各个功能模块的实现函数 ====================
def show_resume_builder():
    """展示个人简历生成器功能"""
    st.title("📄 个人简历生成器")

    # ---------- 初始化会话状态 ----------
    fields = ["name", "phone", "email", "birth", "edu", "salary",
              "contact_time", "language", "skills", "intro", "photo"]
    for f in fields:
        if f not in st.session_state:
            st.session_state[f] = "" if f != "skills" else []
    if "gender" not in st.session_state:
        st.session_state.gender = "男"

    # ---------- 左右分栏 ----------
    left, right = st.columns([1, 1])

    # 左侧：填写信息
    with left:
        st.header("① 填写信息")
        st.text_input("姓名", key="name")
        st.radio("性别", ["男", "女", "其他"], horizontal=True, key="gender")
        st.text_input("电话", key="phone")
        st.text_input("邮箱", key="email")
        st.date_input("出生日期", value=date(1990, 1, 1), key="birth")
        st.selectbox("学历", ["高中", "专科", "本科", "硕士", "博士"], key="edu")
        st.slider("工作经验（年）", 0, 30, 0, key="exp")
        st.text_input("期望薪资（如 10k-15k）", key="salary")
        st.time_input("每日最佳联系时间", value=None, key="contact_time")
        st.text_area("语言能力", key="language")
        st.multiselect(
            "技能（可多选）",
            ["Python", "Java", "C/C++", "数据分析", "机器学习", "前端", "SQL", "Office"],
            key="skills"
        )
        st.text_area("个人简介", key="intro")
        st.file_uploader("上传个人照片（jpg/png）", type=["jpg", "jpeg", "png"], key="photo")

    # 右侧：实时预览
    with right:
        st.header("② 简历预览")
        if st.session_state.photo:
            st.image(st.session_state.photo, width=150)
        else:
            st.info("📷 暂无照片")

        st.subheader(st.session_state.name or "姓名未填")
        st.write(f"性别：{st.session_state.gender}")
        st.write(f"出生日期：{st.session_state.birth}")
        st.write(f"电话：{st.session_state.phone or '未填'}")
        st.write(f"邮箱：{st.session_state.email or '未填'}")
        st.write(f"学历：{st.session_state.edu}")
        st.write(f"工作经验：{st.session_state.exp} 年")
        st.write(f"期望薪资：{st.session_state.salary or '未填'}")
        st.write(f"最佳联系时间：{st.session_state.contact_time or '未填'}")
        st.write(f"语言能力：{st.session_state.language or '暂无'}")
        st.write(f"技能：{', '.join(st.session_state.skills) or '暂无'}")

        st.write("---")
        st.write("**个人简介：**")
        st.write(st.session_state.intro or "这个人很神秘，没有留下任何介绍。")

        # 下载简历
        md_content = "\n\n".join([
            f"# {st.session_state.name or '姓名未填'}",
            f"> 性别：{st.session_state.gender}  |  出生日期：{st.session_state.birth}",
            f"> 电话：{st.session_state.phone}  |  邮箱：{st.session_state.email}",
            f"> 学历：{st.session_state.edu}  |  工作经验：{st.session_state.exp} 年",
            f"> 期望薪资：{st.session_state.salary}  |  最佳联系时间：{st.session_state.contact_time}",
            "## 语言能力",
            st.session_state.language or "暂无",
            "## 技能",
            ", ".join(st.session_state.skills) or "暂无",
            "## 个人简介",
            st.session_state.intro or "暂无"
        ])
        st.download_button(
            label="📥 下载 Markdown 简历",
            data=md_content,
            file_name=f"{st.session_state.name or 'resume'}.md",
            mime="text/markdown"
        )

def show_video_center():
    """展示视频中心功能"""
    st.title("🎬 视频中心")

    # 视频库
    video_arr = [
        {
            "title": "还珠格格第一部-第1集",
            "url": "https://www.w3schools.com/html/movie.mp4"
        },
        {
            "title": "还珠格格第一部-第2集",
            "url": "https://media.w3.org/2010/05/sintel/trailer.mp4"
        },
        {
            "title": "还珠格格第一部-第3集",
            "url": "https://www.w3school.com.cn/example/html5/mov_bbb.mp4"
        }
    ]

    # 初始化会话状态
    if "video_ind" not in st.session_state:
        st.session_state.video_ind = 0

    # 标题和播放器
    st.title(video_arr[st.session_state.video_ind]["title"])
    st.video(video_arr[st.session_state.video_ind]["url"])

    # 选集按钮
    st.write("**选集**")
    cols = st.columns(3)
    for i, v in enumerate(video_arr):
        with cols[i % 3]:
            if st.button(f"第 {i+1} 集", key=f"video_btn_{i}"):
                st.session_state.video_ind = i
                st.rerun()

def show_music_player():
    """展示简易音乐播放器功能"""
    st.title("🎵 简易音乐播放器")

    SONGS = [
        {
            "title": "Bohemian Rhapsody",
            "artist": "Queen",
            "url": "https://www.soundhelix.com/examples/mp3/SoundHelix-Song-1.mp3",
            "cover": "http://p2.music.126.net/Uo4LZ1Zm3Tghhx9PPwE_rQ==/109951168243051543.jpg?param=130y130"
        },
        {
            "title": "Shape of You",
            "artist": "Ed Sheeran",
            "url": "https://www.soundhelix.com/examples/mp3/SoundHelix-Song-2.mp3",
            "cover": "http://p1.music.126.net/o7MDNAZR3HD1YAWqX5HLQg==/109951170065775969.jpg?param=130y130"
        },
        {
            "title": "Blinding Lights",
            "artist": "The Weeknd",
            "url": "https://www.soundhelix.com/examples/mp3/SoundHelix-Song-3.mp3",
            "cover": "http://p1.music.126.net/8dJidkWj4p6etdQ9FD0U_A==/109951168473523798.jpg?param=130y130"
        }
    ]

    # 初始化会话状态
    if "music_idx" not in st.session_state:
        st.session_state.music_idx = 0

    song = SONGS[st.session_state.music_idx]

    # 专辑封面和信息
    st.image(song["cover"], width=300)
    st.markdown(f'**{song["title"]}**')
    st.caption(f'歌手：{song["artist"]}')

    # 上一首/下一首按钮
    c1, c2 = st.columns(2)
    with c1:
        if st.button("⏮️ 上一首", use_container_width=True):
            st.session_state.music_idx = (st.session_state.music_idx - 1) % len(SONGS)
            st.rerun()
    with c2:
        if st.button("⏭️ 下一首", use_container_width=True):
            st.session_state.music_idx = (st.session_state.music_idx + 1) % len(SONGS)
            st.rerun()

    # 音频播放器
    audio_html = f'''
    <audio controls autoplay style="width:100%">
      <source src="{song['url']}" type="audio/mpeg">
      您的浏览器不支持 audio 元素.
    </audio>
    '''
    st.components.v1.html(audio_html, height=60)

    # 歌曲列表
    st.markdown("---")
    st.markdown("**歌曲列表**")
    for i, s in enumerate(SONGS):
        if st.button(f"{i+1}. {s['title']} - {s['artist']}", key=f"song_btn_{i}"):
            st.session_state.music_idx = i
            st.rerun()

def show_photo_album():
    """展示相册网站功能"""
    st.title("🖼️ 相册网站")

    # 图片数据
    image_ua = [
        {
            "url": "https://www.2008php.com/2011_Website_appreciate/2011-09-14/20110914015859.jpg",
            "text": "鱼"
        },
        {
            "url": "https://ts1.tc.mm.bing.net/th/id/R-C.6c63b05282aa0eb6f847dbc882e73798?rik=jL851MTZE764dA&riu=http%3a%2f%2fn.sinaimg.cn%2fsinacn10121%2f600%2fw1920h1080%2f20190411%2f60fe-hvntnkq8059653.jpg&ehk=mhKCvdWuzV1ikZTnXHLp2fb9kJHiyrLs9zGexgHOWUM%3d&risl=&pid=ImgRaw&r=0",
            "text": "狗"
        },
        {
            "url": "https://pic4.zhimg.com/v2-a2c9c4f88ba1f459c5e6239368cc0337_r.jpg",
            "text": "猫"
        }
    ]

    # 初始化会话状态
    if "photo_ind" not in st.session_state:
        st.session_state.photo_ind = 0

    # 切换图片函数
    def nextImg():
        st.session_state.photo_ind = (st.session_state.photo_ind + 1) % len(image_ua)

    def prevImg():
        st.session_state.photo_ind = (st.session_state.photo_ind - 1) % len(image_ua)

    # 显示图片
    current_img = image_ua[st.session_state.photo_ind]
    st.image(
        current_img["url"],
        caption=current_img["text"],
        width="stretch"
    )

    # 切换按钮
    cl1, cl2 = st.columns(2)
    with cl1:
        st.button("上一张", on_click=prevImg, use_container_width=True)
    with cl2:
        st.button("下一张", on_click=nextImg, use_container_width=True)

def show_nanning_clothes_dashboard():
    """展示南宁服装店铺数据仪表盘"""
    st.title("📊 南宁服装店铺数据仪表盘")

    # 构造数据
    shop_data = {
        "店铺名称": ["南宁万象城优衣库", "航洋城ZARA", "朝阳广场以纯", "东盟盛天地HM", "江南万达森马", "青秀万达李宁"],
        "评分": [4.7, 4.8, 4.5, 4.6, 4.4, 4.9],
        "客单价(元)": [299, 459, 199, 329, 159, 289],
        "地址": ["青秀区民族大道136号万象城", "青秀区民族大道131号航洋城", "兴宁区朝阳路38号", 
                 "青秀区中越路8号盛天地", "江南区亭洪路48号万达", "青秀区东葛路118号万达"],
        "longitude": [108.3412, 108.3389, 108.3156, 108.3458, 108.3025, 108.3288],
        "latitude": [22.8125, 22.8188, 22.8236, 22.8168, 22.8015, 22.8268]
    }
    shop_df = pd.DataFrame(shop_data)

    # 价格走势数据
    months = [f"{i:02d}月" for i in range(1, 13)]
    price_trend_data = {
        "月份": months,
        "南宁万象城优衣库": np.random.randint(280, 320, 12),
        "航洋城ZARA": np.random.randint(420, 480, 12),
        "朝阳广场以纯": np.random.randint(180, 220, 12),
        "东盟盛天地HM": np.random.randint(300, 350, 12),
        "江南万达森马": np.random.randint(140, 180, 12)
    }
    price_trend_df = pd.DataFrame(price_trend_data).set_index("月份")

    # 客流数据
    time_data = {
        "时段": ["10:00", "12:00", "14:00", "16:00", "18:00", "20:00", "22:00"],
        "客流量": [60, 80, 100, 120, 200, 250, 180]
    }
    time_df = pd.DataFrame(time_data).set_index("时段")

    # 展示内容
    st.header("📍 南宁服装店铺分布")
    st.map(shop_df[["latitude", "longitude", "店铺名称"]], zoom=11)

    st.header("⭐ 店铺评分")
    st.bar_chart(shop_df.set_index("店铺名称")["评分"], color="#2196F3")

    st.header("📈 店铺12个月客单价走势")
    st.line_chart(price_trend_df, color=["#FF5722", "#4CAF50", "#9C27B0", "#FFC107", "#E91E63"])

    st.header("👥 店铺客流高峰时段")
    st.area_chart(time_df, color="#9C27B0")

    st.header("📋 店铺详情信息")
    st.dataframe(shop_df[["店铺名称", "评分", "客单价(元)", "地址"]], use_container_width=True)

def show_lady_gaga_archive():
    """展示Lady Gaga数字档案"""
    st.title("🌟 Lady Gaga - 艺术数字档案")

    # 自定义CSS
    st.markdown('''
        <style>
        .main {background-color: #ffffff; color: #000000;}
        .stApp {background-color: #ffffff;}
        h1, h2, h3 {color: #000000; text-shadow: none;}
        .metric-label {color: #000000 !important;}
        .metric-value {color: #000000 !important;}
        .metric-delta {color: #000000 !important;}
        table {background-color: #f5f5f5; border: 1px solid #000000;}
        th, td {color: #000000;}
        .stProgress > div > div {background-color: #000000;}
        </style>  
    ''', unsafe_allow_html=True)

    # 基础信息
    st.header("🖃 基础信息")
    st.markdown("**艺人ID**: GAGA-2008-001")
    st.markdown("**出道时间**: 2008-08-19 | **艺术状态**: 🟢 活跃")
    st.markdown("**全球粉丝数**: 1.2亿+ | **影响力等级**: 🟡 S+")

    # 艺术能力矩阵
    st.header("🎯 艺术能力矩阵")
    col1, col2, col3 = st.columns(3)
    with col1:
        st.metric(label="声乐表现", value="98%", delta="+2%")
    with col2:
        st.metric(label="舞台创作", value="95%", delta="+1%")
    with col3:
        st.metric(label="时尚设计", value="100%", delta="+5%")

    # 专辑进度
    st.header("🗸 专辑创作进度")
    st.progress(85, text="《Chromatica》系列创作完成度")

    # 任务日志
    st.header("📝 演艺任务日志")
    task_data = {
        "日期": ["2020-05-29", "2022-01-30", "2024-09-12"],
        "任务": ["Chromatica专辑发行", "超级碗中场秀表演", "Joker 2电影拍摄"],
        "状态": ["✅ 完成", "✅ 完成", "🔄 进行中"],
        "难度": ["⭐⭐⭐", "⭐⭐⭐⭐", "⭐⭐⭐⭐⭐"]
    }
    task_df = pd.DataFrame(task_data)
    st.table(task_df)

    # 音乐制作逻辑（示例代码展示）
    st.header("🎼 音乐制作核心逻辑")
    code_snippet = '''
def produce_music_album(album_name, genre):
    # 音乐制作核心流程：根据流派和情绪创作旋律列表
    track_list = compose_melody(genre, mood="energetic")
    # 为旋律编写歌词，主题为自我赋能
    lyrics = write_lyrics(track_list, theme="self-empowerment")
    # 对旋律进行音频混音，设置母带处理级别为0.95
    mixed_tracks = audio_mixing(track_list, master_level=0.95)
    # 发行制作完成的专辑
    release_album(album_name, mixed_tracks, lyrics)
    # 返回专辑制作完成的提示信息
    return f"专辑{album_name}制作完成，包含{len(track_list)}首曲目"

# 执行《Born This Way》专辑制作
produce_music_album("Born This Way", "Pop/Rock")
    '''
    st.code(code_snippet, language="python")

    # 系统日志
    st.header("📜 演艺事业系统日志")
    st.markdown('''
>  SYSTEM_LOG: 演艺里程碑更新 - **斩获奥斯卡最佳原创歌曲奖**
>  TASK: 电影《一个明星的诞生》原声《Shallow》制作与推广
>  TIMESTAMP: 2019-02-24 20:15:00
>  系统状态: 在线 | 事业进度: 已达成92%
>  NEXT_TARGET: 启动全球巡回演唱会「The Chromatica Ball」筹备
    ''')

# ==================== 主程序入口 ====================
# 功能映射字典
function_map = {
    "📄 个人简历生成器": show_resume_builder,
    "🎬 视频中心": show_video_center,
    "🎵 简易音乐播放器": show_music_player,
    "🖼️ 相册网站": show_photo_album,
    "📊 南宁服装店铺数据仪表盘": show_nanning_clothes_dashboard,
    "🌟 Lady Gaga - 数字档案": show_lady_gaga_archive
}

# 初始化选中的功能
if "selected_func" not in st.session_state:
    st.session_state.selected_func = list(function_map.keys())[0]

# ==================== 侧边栏配置 ====================
with st.sidebar:
    st.title("📋 功能菜单")
    st.divider()
    
    # 侧边栏纵向按钮
    for func_name in function_map.keys():
        # 按钮样式优化：选中的功能按钮高亮
        is_selected = func_name == st.session_state.selected_func
        if st.button(
            func_name, 
            key=f"sidebar_btn_{func_name}",
            use_container_width=True,
            type="primary" if is_selected else "secondary"
        ):
            st.session_state.selected_func = func_name
            st.rerun()
    
    st.divider()
    st.caption("© 2025 功能展示中心")

# ==================== 主内容区 ====================
# 显示选中的功能内容
function_map[st.session_state.selected_func]()
