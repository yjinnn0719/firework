"""
불꽃놀이 시뮬레이션 Streamlit 웹 애플리케이션
메인 애플리케이션 파일
"""

import streamlit as st
import numpy as np
import matplotlib.pyplot as plt
import time
from fireworks_simulator import FireworksSimulator
import random

# 페이지 설정
st.set_page_config(
    page_title="불꽃놀이 시뮬레이션",
    page_icon="🎆",
    layout="wide"
)

# 세션 상태 초기화
if 'simulator' not in st.session_state:
    st.session_state.simulator = FireworksSimulator(width=800, height=600)
    st.session_state.is_playing = True
    st.session_state.frame_count = 0
    st.session_state.last_launch_time = 0

# 색상 팔레트 정의
COLOR_PRESETS = {
    "클래식 레드": [(255, 0, 0), (255, 100, 0)],
    "블루 화이트": [(0, 100, 255), (200, 200, 255), (255, 255, 255)],
    "레인보우": [(255, 0, 0), (255, 165, 0), (255, 255, 0), 
                (0, 255, 0), (0, 0, 255), (75, 0, 130), (238, 130, 238)],
    "골드": [(255, 215, 0), (255, 255, 0), (255, 200, 0)],
    "그린 블루": [(0, 255, 100), (0, 200, 255), (100, 255, 200)],
    "핑크 퍼플": [(255, 20, 147), (255, 105, 180), (186, 85, 211), (138, 43, 226)],
}

def generate_random_colors(num_colors=3):
    """랜덤 색상 생성"""
    colors = []
    for _ in range(num_colors):
        r = random.randint(50, 255)
        g = random.randint(50, 255)
        b = random.randint(50, 255)
        colors.append((r, g, b))
    return colors

def blend_colors(color1, color2, ratio=0.5):
    """두 색상을 블렌딩 (0-1 범위의 색상)"""
    return tuple(c1 * (1 - ratio) + c2 * ratio for c1, c2 in zip(color1, color2))

# 메인 타이틀
st.title("🎆 불꽃놀이 시뮬레이션")
st.markdown("---")

# 사이드바 컨트롤
with st.sidebar:
    st.header("⚙️ 설정")
    
    # 재생/일시정지 버튼
    if st.button("▶️ 재생" if not st.session_state.is_playing else "⏸️ 일시정지"):
        st.session_state.is_playing = not st.session_state.is_playing
    
    # 리셋 버튼
    if st.button("🔄 리셋"):
        st.session_state.simulator.clear()
        st.session_state.frame_count = 0
        st.rerun()
    
    st.markdown("---")
    
    # 자동 발사 설정
    auto_launch = st.checkbox("자동 발사", value=True, help="자동으로 불꽃놀이가 발사됩니다")
    
    if auto_launch:
        # 불꽃놀이 개수
        num_fireworks = st.slider(
            "불꽃놀이 개수",
            min_value=1,
            max_value=10,
            value=3,
            help="동시에 발사되는 불꽃놀이의 개수"
        )
        
        # 발사 간격
        launch_interval = st.slider(
            "발사 간격 (프레임)",
            min_value=10,
            max_value=100,
            value=30,
            help="불꽃놀이 발사 사이의 프레임 간격"
        )
    else:
        num_fireworks = 1
        launch_interval = 1000  # 자동 발사 안 함
    
    st.markdown("---")
    
    # 패턴 선택
    pattern_type = st.selectbox(
        "폭발 패턴",
        options=['circular', 'spiral', 'multi_stage', 'willow'],
        format_func=lambda x: {
            'circular': '원형 폭발',
            'spiral': '나선형 폭발',
            'multi_stage': '다단계 폭발',
            'willow': '버드나무형 폭발'
        }[x],
        help="불꽃놀이의 폭발 패턴을 선택하세요"
    )
    
    st.markdown("---")
    
    # 색상 설정
    st.subheader("🎨 색상 설정")
    
    color_mode = st.radio(
        "색상 모드",
        options=["팔레트 선택", "커스텀 색상", "랜덤 색상"],
        help="불꽃놀이의 색상 모드를 선택하세요"
    )
    
    if color_mode == "팔레트 선택":
        color_preset = st.selectbox(
            "색상 팔레트",
            options=list(COLOR_PRESETS.keys()),
            help="사전 정의된 색상 팔레트를 선택하세요"
        )
        colors = COLOR_PRESETS[color_preset]
        
        # 여러 팔레트 선택 가능
        use_multiple_presets = st.checkbox("여러 팔레트 조합", value=False)
        if use_multiple_presets:
            selected_presets = st.multiselect(
                "추가 팔레트 선택",
                options=list(COLOR_PRESETS.keys()),
                default=[],
                help="여러 팔레트를 선택하여 더 다양한 색상을 사용하세요"
            )
            if selected_presets:
                colors = list(colors)
                for preset_name in selected_presets:
                    colors.extend(COLOR_PRESETS[preset_name])
    
    elif color_mode == "커스텀 색상":
        num_custom_colors = st.slider("색상 개수", 1, 5, 2)
        colors = []
        for i in range(num_custom_colors):
            custom_color = st.color_picker(f"색상 {i+1}", value=["#FF0000", "#00FF00", "#0000FF", "#FFFF00", "#FF00FF"][i % 5], key=f"color_{i}")
            rgb = tuple(int(custom_color[j:j+2], 16) for j in (1, 3, 5))
            colors.append(rgb)
    
    else:  # 랜덤 색상
        num_random_colors = st.slider("랜덤 색상 개수", 2, 7, 4)
        colors = generate_random_colors(num_random_colors)
        if st.button("🎲 색상 다시 생성"):
            colors = generate_random_colors(num_random_colors)
            st.rerun()
    
    # 자동 발사 시 랜덤 색상 사용 옵션
    use_random_on_auto = st.checkbox("자동 발사 시 랜덤 색상", value=True, help="자동 발사 시마다 랜덤 색상 사용")
    
    st.markdown("---")
    
    # 파티클 설정
    st.subheader("파티클 설정")
    
    num_particles = st.slider(
        "파티클 개수",
        min_value=20,
        max_value=200,
        value=50,
        help="각 불꽃놀이당 파티클 개수"
    )
    
    speed = st.slider(
        "폭발 속도",
        min_value=1.0,
        max_value=15.0,
        value=9.0,  # 기본값을 9.0으로 설정
        step=0.5,
        help="파티클의 초기 속도"
    )
    
    lifetime = st.slider(
        "파티클 수명",
        min_value=20,
        max_value=120,
        value=60,
        help="파티클이 살아있는 프레임 수"
    )
    
    gravity = st.slider(
        "중력 효과",
        min_value=0.0,
        max_value=0.5,
        value=0.1,
        step=0.01,
        help="중력 가속도"
    )
    
    st.markdown("---")
    
    # 수동 발사 버튼 (모든 변수가 정의된 후에 배치)
    st.subheader("🎆 불꽃 발사")
    if st.button("🚀 불꽃 발사하기", use_container_width=True, type="primary"):
        # 랜덤 위치에 불꽃 발사
        x = np.random.uniform(200, 600)
        y = np.random.uniform(300, 500)
        
        # 랜덤 색상 사용 옵션이 켜져 있으면 랜덤 색상 사용
        firework_colors = generate_random_colors(random.randint(2, 5)) if use_random_on_auto else colors
        
        st.session_state.simulator.launch_firework(
            pattern_type=pattern_type,
            x=x,
            y=y,
            colors=firework_colors,
            num_particles=num_particles,
            speed=speed,
            lifetime=lifetime,
            gravity=gravity
        )
        st.rerun()
    
    st.markdown("---")
    
    # 배경색 설정
    bg_color = st.color_picker("배경색", value="#000000")
    
    st.markdown("---")
    
    # 정보 표시
    st.subheader("📊 정보")
    st.metric("활성 파티클 수", len(st.session_state.simulator.get_particles()))
    st.metric("프레임 수", st.session_state.frame_count)

# 메인 캔버스 영역
col1, col2, col3 = st.columns([1, 8, 1])

with col2:
    # Matplotlib 그림 생성 - 성능 최적화
    fig, ax = plt.subplots(figsize=(10, 7.5), dpi=80)  # DPI 조정으로 성능 향상
    ax.set_xlim(0, 800)
    ax.set_ylim(0, 600)
    ax.set_aspect('equal')
    ax.axis('off')
    plt.tight_layout(pad=0)  # 여백 최소화
    
    # 배경색 설정
    bg_rgb = tuple(int(bg_color[i:i+2], 16) / 255.0 for i in (1, 3, 5))
    fig.patch.set_facecolor(bg_rgb)
    ax.set_facecolor(bg_rgb)
    
    # 파티클 그리기 - 잔상 효과가 있는 선과 꼬리
    particles = st.session_state.simulator.get_particles()
    
    if particles:
        # 잔상 효과가 있는 선 그리기
        for particle in particles:
            if hasattr(particle, 'trail_history') and len(particle.trail_history) > 1:
                # 색상 변환
                color = tuple(c / 255.0 for c in particle.color)
                
                # 잔상 히스토리를 사용하여 여러 선분 그리기
                trail = particle.trail_history
                
                # 각 선분을 그리되, 꼬리쪽으로 갈수록 투명하게
                for i in range(len(trail) - 1):
                    x1, y1 = trail[i]
                    x2, y2 = trail[i + 1]
                    
                    # 꼬리 위치에 따른 알파 값 (뒤로 갈수록 투명)
                    trail_ratio = i / len(trail) if len(trail) > 1 else 0
                    # 뒤쪽(꼬리)이 더 투명하게
                    trail_alpha = particle.alpha * (1 - trail_ratio * 0.7)  # 꼬리쪽은 최대 70%까지 투명
                    
                    # 선 두께 (앞쪽이 더 두껍게)
                    life_ratio = particle.lifetime / particle.max_lifetime if particle.max_lifetime > 0 else 0
                    eased_thickness = 1 - (1 - life_ratio) ** 1.5
                    base_width = max(1.5, eased_thickness * 3 + 1)
                    # 꼬리쪽으로 갈수록 얇게
                    linewidth = base_width * (1 - trail_ratio * 0.6)
                    
                    # 움직임이 있고 알파가 충분한 경우에만 그리기
                    if trail_alpha > 0.05:
                        ax.plot(
                            [x1, x2],
                            [y1, y2],
                            color=(*color, trail_alpha),
                            linewidth=max(0.5, linewidth),
                            alpha=trail_alpha,
                            zorder=10 - int(trail_ratio * 2),  # 뒤쪽이 앞쪽보다 낮은 zorder
                            solid_capstyle='round',
                            solid_joinstyle='round'
                        )
    
    # 자동 발사 로직
    if st.session_state.is_playing and auto_launch:
        current_time = st.session_state.frame_count
        
        if current_time - st.session_state.last_launch_time >= launch_interval:
            # 랜덤 위치에 불꽃놀이 발사
            for _ in range(num_fireworks):
                x = np.random.uniform(200, 600)
                y = np.random.uniform(400, 550)
                
                # 랜덤 색상 사용 옵션이 켜져 있으면 랜덤 색상 사용
                if use_random_on_auto:
                    firework_colors = generate_random_colors(random.randint(2, 5))
                else:
                    firework_colors = colors
                
                st.session_state.simulator.launch_firework(
                    pattern_type=pattern_type,
                    x=x,
                    y=y,
                    colors=firework_colors,
                    num_particles=num_particles,
                    speed=speed,
                    lifetime=lifetime,
                    gravity=gravity
                )
            
            st.session_state.last_launch_time = current_time
    
    # 시뮬레이션 업데이트
    if st.session_state.is_playing:
        st.session_state.simulator.update()
        st.session_state.frame_count += 1
    
    # 플롯 표시
    st.pyplot(fig, use_container_width=True)
    plt.close(fig)
    
    # 자동 새로고침 (애니메이션 효과) - 더 부드럽게
    if st.session_state.is_playing:
        time.sleep(0.008)  # 약 125 FPS로 더 부드럽게
        st.rerun()

# 하단 정보
st.markdown("---")
st.markdown("""
### 사용 방법
1. **"🚀 불꽃 발사하기" 버튼**을 클릭하여 수동으로 불꽃을 발사하세요!
2. **자동 발사** 옵션을 켜면 자동으로 불꽃놀이가 발사됩니다 (기본값: 켜짐)
3. 사이드바에서 다양한 설정을 조절하세요
4. **폭발 패턴**을 선택하여 다양한 불꽃놀이 효과를 확인하세요
5. **색상 팔레트**를 변경하여 다양한 색상 조합을 시도해보세요
6. **재생/일시정지** 버튼으로 애니메이션을 제어하세요

### 팁
- 파티클 개수를 늘리면 더 화려한 효과를 볼 수 있습니다
- 중력을 높이면 파티클이 더 빨리 떨어집니다
- 다단계 폭발 패턴은 특히 인상적인 효과를 만듭니다
- 불꽃 발사 버튼을 여러 번 클릭하여 동시에 여러 불꽃놀이를 즐겨보세요!
""")
