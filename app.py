# ==================================================
# 1. استدعاء المكتبات المطلوبة
# ==================================================

import streamlit as st
import matplotlib.pyplot as plt
import numpy as np
import time
from collections import deque

# ==================================================
# 2. إعدادات صفحة التطبيق
# ==================================================

st.set_page_config(
    page_title="BFS Maze Solver",
    page_icon="🧩",
    layout="centered"
)

# ==================================================
# 3. عنوان ووصف المشروع
# ==================================================

st.title("🧩 BFS Maze Solver")

st.write(
    "Explore how Breadth-First Search solves a maze."
)

st.info(
    "BFS finds the shortest path from Start to Goal."
)

# ==================================================
# 4. إنشاء المتاهة
# ==================================================

# 0 = مكان مفتوح نقدر نمشي فيه
# 1 = حائط ممنوع المرور منه

maze = [
    [0, 0, 1, 0, 0, 0, 1, 0, 0, 0],
    [1, 0, 1, 0, 1, 0, 1, 0, 1, 0],
    [0, 0, 0, 0, 1, 0, 0, 0, 1, 0],
    [0, 1, 1, 0, 1, 1, 1, 0, 1, 0],
    [0, 0, 0, 0, 0, 0, 0, 0, 1, 0],
    [1, 1, 1, 1, 1, 0, 1, 1, 1, 0],
    [0, 0, 0, 0, 0, 0, 0, 0, 0, 0],
    [0, 1, 1, 1, 1, 1, 1, 1, 1, 0],
    [0, 0, 0, 0, 0, 0, 0, 0, 1, 0],
    [1, 1, 1, 1, 1, 1, 1, 0, 0, 0]
]

# تحديد نقطة البداية
start = (0, 0)

# تحديد نقطة النهاية
goal = (9, 9)

# ==================================================
# 5. دالة رسم المتاهة
# ==================================================

def draw_maze(explored=None, path=None):

    # لو مفيش خلايا اتفحصت، نبدأ بقوائم فارغة
    if explored is None:
        explored = []

    if path is None:
        path = []

    # تحويل المتاهة إلى NumPy Array
    # عشان نقدر نغير ألوان الخلايا بسهولة
    display_maze = np.array(maze)

    # تلوين الخلايا التي فحصتها BFS باللون الأزرق
    for cell in explored:
        if cell != start and cell != goal:
            display_maze[cell] = 2

    # تلوين المسار النهائي باللون الأخضر
    for cell in path:
        if cell != start and cell != goal:
            display_maze[cell] = 3

    # إنشاء مساحة الرسم
    fig, ax = plt.subplots(figsize=(7, 7))

    # تحديد ألوان الخلايا:
    # الأبيض = مكان مفتوح
    # الأسود = حائط
    # الأزرق = خلية تم استكشافها
    # الأخضر = المسار النهائي
    from matplotlib.colors import ListedColormap

    colors = ListedColormap([
        "white",
        "black",
        "lightskyblue",
        "limegreen"
    ])

    # رسم المتاهة بالألوان المحددة
    ax.imshow(display_maze, cmap=colors, vmin=0, vmax=3)

    # رسم خطوط تفصل الخلايا عن بعضها
    ax.set_xticks(np.arange(-0.5, 10, 1), minor=True)
    ax.set_yticks(np.arange(-0.5, 10, 1), minor=True)

    ax.grid(
        which="minor",
        color="gray",
        linewidth=1
    )

    # كتابة S عند نقطة البداية
    ax.text(
        start[1], start[0], "S",
        ha="center", va="center",
        color="green",
        fontsize=15,
        fontweight="bold"
    )

    # كتابة G عند نقطة النهاية
    ax.text(
        goal[1], goal[0], "G",
        ha="center", va="center",
        color="red",
        fontsize=15,
        fontweight="bold"
    )

    # إخفاء أرقام المحاور
    ax.set_xticks([])
    ax.set_yticks([])

    # عرض الرسم
    st.pyplot(fig)

    # إغلاق الشكل لتوفير الذاكرة
    plt.close(fig)


# ==================================================
# 6. خوارزمية BFS
# ==================================================

def bfs(maze, start, goal):

    # عدد الصفوف والأعمدة في المتاهة
    rows = len(maze)
    cols = len(maze[0])

    # إنشاء Queue لتخزين الخلايا التي سنفحصها
    # deque تسمح بإضافة العناصر من النهاية وحذفها من البداية
    queue = deque([start])

    # تخزين الخلايا التي زرناها حتى لا نكرر زيارتها
    visited = {start}

    # تخزين الأب لكل خلية حتى نقدر نرجع للمسار النهائي
    parent = {start: None}

    # تخزين ترتيب الخلايا التي فحصتها الخوارزمية
    explored = []

    # تحديد الاتجاهات الأربعة الممكنة للحركة
    directions = [
        (-1, 0),  # أعلى
        (1, 0),   # أسفل
        (0, -1),  # يسار
        (0, 1)    # يمين
    ]

    # نستمر طالما فيه خلايا داخل الـ Queue
    while queue:

        # نأخذ أول خلية دخلت الـ Queue
        current = queue.popleft()

        # نسجل أن الخوارزمية فحصت الخلية دي
        explored.append(current)

        # لو وصلنا لنقطة النهاية نوقف البحث
        if current == goal:
            break

        # تجربة الاتجاهات الأربعة
        for direction in directions:

            # حساب إحداثيات الخلية المجاورة
            new_row = current[0] + direction[0]
            new_col = current[1] + direction[1]

            neighbor = (new_row, new_col)

            # التأكد أن الخلية داخل حدود المتاهة
            inside_maze = (
                0 <= new_row < rows
                and 0 <= new_col < cols
            )

            # التأكد أن الخلية مفتوحة ولم تتم زيارتها قبل كده
            if (
                inside_maze
                and maze[new_row][new_col] == 0
                and neighbor not in visited
            ):

                # تسجيل الخلية كخلية تمت زيارتها
                visited.add(neighbor)

                # تسجيل الخلية الحالية باعتبارها الأب للخلية الجديدة
                parent[neighbor] = current

                # إضافة الخلية الجديدة إلى نهاية الـ Queue
                queue.append(neighbor)

    # ==================================================
    # 7. إعادة بناء المسار النهائي
    # ==================================================

    path = []

    # لو وصلنا للنهاية نرجع من الهدف للبداية
    if goal in parent:

        current = goal

        while current is not None:

            # إضافة الخلية الحالية إلى المسار
            path.append(current)

            # الرجوع إلى الخلية الأب
            current = parent[current]

        # عكس الترتيب ليبدأ المسار من Start وينتهي عند Goal
        path.reverse()

    # إرجاع نتائج الخوارزمية
    return explored, path


# ==================================================
# 8. عرض المتاهة قبل تشغيل الخوارزمية
# ==================================================

st.subheader("Our Maze")

draw_maze()

# توضيح معاني الألوان
st.markdown(
    "🟦 Explored Cells  |  "
    "🟩 Shortest Path  |  "
    "⬛ Walls  |  "
    "⬜ Free Cells"
)

# ==================================================
# 9. زرار تشغيل BFS
# ==================================================

if st.button("🚀 Start BFS Search", use_container_width=True):

    # تشغيل خوارزمية BFS والحصول على النتائج
    explored, path = bfs(maze, start, goal)

    # إنشاء مكان مخصص لتحديث الرسم أثناء الأنيميشن
    animation_area = st.empty()

    # إنشاء مكان لعرض حالة البحث
    status_area = st.empty()

    # ==================================================
    # 10. عرض حركة استكشاف الخلايا
    # ==================================================

    status_area.info("🔍 BFS is exploring the maze...")

    # عرض الخلايا المستكشفة على دفعات
    # كل دفعة تحتوي على 3 خلايا
    for i in range(0, len(explored), 3):

        # أخذ الخلايا التي تم استكشافها حتى اللحظة
        current_explored = explored[:i + 3]

        # رسم المتاهة بعد تحديث الخلايا المستكشفة
        with animation_area.container():
            draw_maze(current_explored)

        # إيقاف بسيط لإظهار الحركة للمستخدم
        time.sleep(0.08)

    # ==================================================
    # 11. عرض المسار النهائي
    # ==================================================

    if path:

        # عرض المتاهة مرة أخيرة مع المسار النهائي
        with animation_area.container():
            draw_maze(explored, path)

        status_area.success("✅ BFS Found the Shortest Path!")

        # حساب عدد الخلايا التي تم استكشافها
        explored_count = len(explored)

        # حساب عدد خطوات المسار
        # عدد الخطوات يساوي عدد الخلايا ناقص خلية البداية
        path_steps = len(path) - 1

        # عرض الإحصائيات
        st.subheader("📊 Search Results")

        col1, col2 = st.columns(2)

        with col1:
            st.metric(
                "Explored Cells",
                explored_count
            )

        with col2:
            st.metric(
                "Path Steps",
                path_steps
            )

        # عرض المسار بالإحداثيات
        st.write("**Final Path:**")
        st.write(" → ".join(str(cell) for cell in path))

    else:

        # لو مفيش طريق يوصل للنهاية
        status_area.error("❌ No path found!")