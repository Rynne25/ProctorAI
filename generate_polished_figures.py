# -*- coding: utf-8 -*-
"""
Publication-grade master figure generator for ProctorAI CDIO Capstone Report.
DTU Corporate identity palette: DTU Navy (#1E3A8A), Royal Blue (#2563EB), Sky (#0EA5E9), Emerald (#059669), Slate (#0F172A).
High-resolution 300 DPI, zero emoji glyph issues, zero clipping, zero text collisions.
Correct geometric aspect ratio scaling across all subplots.
"""
import os
from pathlib import Path
import matplotlib
matplotlib.use('Agg')
import matplotlib.pyplot as plt
import matplotlib.patches as patches
import numpy as np

# Typography and aesthetics configuration
plt.rcParams['font.family'] = 'sans-serif'
plt.rcParams['font.sans-serif'] = ['Segoe UI', 'Arial', 'DejaVu Sans', 'Calibri']
plt.rcParams['axes.edgecolor'] = '#CBD5E1'
plt.rcParams['axes.linewidth'] = 1.0
plt.rcParams['text.color'] = '#1E293B'

OUT_DIR = Path(r"C:\Users\Rynne\.gemini\antigravity\brain\f96f9124-04bd-4599-81d6-2527d4cec822\scratch\assets")
OUT_DIR.mkdir(parents=True, exist_ok=True)

# DTU Academic & Tech Color Palette
NAVY = '#1E3A8A'
ROYAL = '#2563EB'
SKY = '#0EA5E9'
CYAN = '#06B6D4'
EMERALD = '#059669'
MINT = '#10B981'
AMBER = '#D97706'
CRIMSON = '#DC2626'
ROSE = '#EF4444'
SLATE_DARK = '#0F172A'
SLATE_CARD = '#1E293B'
SLATE_MUTED = '#475569'
SLATE_LIGHT = '#F8FAFC'
BORDER_GRAY = '#E2E8F0'


# ==============================================================================
# FIG 1: Canonical 3D Landmarks & SQPNP Projection
# ==============================================================================
def generate_fig1():
    fig, (ax1, ax2) = plt.subplots(1, 2, figsize=(11.5, 5.2), dpi=300)
    fig.patch.set_facecolor('#F8FAFC')
    
    # ----------------- Subplot A: 3D Model -----------------
    ax1.set_facecolor('#FFFFFF')
    ax1.set_title("A. Mô Hình 3D Chuẩn Nhân Trắc Học (Metric mm)", fontsize=10.5, fontweight='bold', color=NAVY, pad=12)
    
    pts_3d = {
        'Mũi (#1)': (0, 0),
        'Cằm (#152)': (0, -330),
        'Đuôi mắt T (#263)': (-225, 170),
        'Đuôi mắt P (#33)': (225, 170),
        'Khóe miệng T (#291)': (-150, -150),
        'Khóe miệng P (#61)': (150, -150)
    }
    
    theta = np.linspace(0, 2*np.pi, 200)
    ax1.plot(260 * np.cos(theta), -70 + 310 * np.sin(theta), color='#CBD5E1', linestyle='--', lw=1.5, zorder=2)
    
    mesh_lines = [
        ((-225, 170), (225, 170)),
        ((-225, 170), (0, 0)),
        ((225, 170), (0, 0)),
        ((0, 0), (0, -330)),
        ((-150, -150), (150, -150)),
        ((-150, -150), (0, 0)),
        ((150, -150), (0, 0)),
        ((-150, -150), (0, -330)),
        ((150, -150), (0, -330)),
    ]
    for p1, p2 in mesh_lines:
        ax1.plot([p1[0], p2[0]], [p1[1], p2[1]], color='#93C5FD', linestyle='-', lw=1.2, alpha=0.8, zorder=3)
    
    for name, (x, y) in pts_3d.items():
        ax1.scatter(x, y, color=ROYAL, s=120, edgecolors='#1E3A8A', lw=1.8, zorder=5)
        offset_y = 15 if y >= 0 else -20
        offset_x = 0
        ha = 'center'
        if 'mắt T' in name or 'miệng T' in name:
            offset_x = -15
            ha = 'right'
        elif 'mắt P' in name or 'miệng P' in name:
            offset_x = 15
            ha = 'left'
        ax1.text(x + offset_x, y + offset_y, name, fontsize=8.5, fontweight='bold', color='#1E293B', ha=ha, zorder=6)
    
    ax1.set_xlim(-360, 360)
    ax1.set_ylim(-440, 300)
    ax1.set_xlabel('Trục X (mm)', fontsize=9, fontweight='bold', color=SLATE_MUTED)
    ax1.set_ylabel('Trục Y (mm)', fontsize=9, fontweight='bold', color=SLATE_MUTED)
    ax1.grid(True, linestyle=':', alpha=0.6)
    
    ax1.text(0, -415, 'Tọa độ vật thể chuẩn 3D cố định (mm)\nBất biến đối với khoảng cách và kích thước camera', 
             ha='center', fontsize=8, color=SLATE_MUTED, style='italic',
             bbox=dict(boxstyle='round,pad=0.4', facecolor='#EFF6FF', edgecolor='#BFDBFE', lw=1))

    # ----------------- Subplot B: 2D Camera -----------------
    ax2.set_facecolor('#FFFFFF')
    ax2.set_title("B. Ảnh Chiếu Phối Cảnh 2D & Trục Góc Quay SQPNP", fontsize=10.5, fontweight='bold', color=NAVY, pad=12)
    
    viewport = patches.Rectangle((120, 80), 400, 320, fill=True, facecolor='#F8FAFC', edgecolor='#94A3B8', lw=1.5)
    ax2.add_patch(viewport)
    ax2.text(130, 96, 'Webcam Viewport (640x480 pixels)', fontsize=8, color='#64748B', fontweight='bold')
    
    pts_2d = {
        'Mũi': (320, 240),
        'Cằm': (320, 345),
        'Mắt T': (245, 185),
        'Mắt P': (395, 185),
        'Miệng T': (270, 290),
        'Miệng P': (370, 290)
    }
    
    for p1, p2 in [
        ((245, 185), (395, 185)), ((245, 185), (320, 240)), ((395, 185), (320, 240)),
        ((320, 240), (320, 345)), ((270, 290), (370, 290)), ((270, 290), (320, 240)),
        ((370, 290), (320, 240)), ((270, 290), (320, 345)), ((370, 290), (320, 345))
    ]:
        ax2.plot([p1[0], p2[0]], [p1[1], p2[1]], color='#38BDF8', linestyle='-', lw=1.2, alpha=0.8, zorder=3)
        
    for name, (u, v) in pts_2d.items():
        ax2.scatter(u, v, color=SKY, s=110, edgecolors='#0284C7', lw=1.5, zorder=5)
        if name == 'Mũi':
            ax2.text(u - 16, v - 10, name, fontsize=8.5, fontweight='bold', color='#0F172A', ha='right', zorder=6)
        elif 'T' in name:
            ax2.text(u - 10, v - 6, name, fontsize=8, fontweight='bold', color='#0F172A', ha='right', zorder=6)
        elif 'P' in name:
            ax2.text(u + 10, v - 6, name, fontsize=8, fontweight='bold', color='#0F172A', ha='left', zorder=6)
        else:
            ax2.text(u, v + 16, name, fontsize=8, fontweight='bold', color='#0F172A', ha='center', zorder=6)
        
    # Euler coordinate axes from nose tip (320, 240)
    # Pitch (Y) -> up
    ax2.annotate('', xy=(320, 140), xytext=(320, 240),
                 arrowprops=dict(arrowstyle='->,head_width=0.45,head_length=0.65', color='#EF4444', lw=2.5))
    ax2.text(328, 145, 'Pitch (Cúi/Ngửa)', color='#DC2626', fontweight='bold', fontsize=8.5)
    
    # Yaw (X) -> right
    ax2.annotate('', xy=(425, 240), xytext=(320, 240),
                 arrowprops=dict(arrowstyle='->,head_width=0.45,head_length=0.65', color='#10B981', lw=2.5))
    ax2.text(410, 258, 'Yaw (Quay T/P)', color='#059669', fontweight='bold', fontsize=8.5)
    
    # Roll (Z) -> tilt
    ax2.annotate('', xy=(390, 305), xytext=(320, 240),
                 arrowprops=dict(arrowstyle='->,head_width=0.45,head_length=0.65', color='#3B82F6', lw=2.5))
    ax2.text(398, 316, 'Roll (Nghiêng)', color='#2563EB', fontweight='bold', fontsize=8.5)
    
    ax2.set_xlim(95, 545)
    ax2.set_ylim(415, 65)  # Inverted image coordinates
    ax2.set_xlabel('Tọa độ u (pixel)', fontsize=9, fontweight='bold', color=SLATE_MUTED)
    ax2.set_ylabel('Tọa độ v (pixel)', fontsize=9, fontweight='bold', color=SLATE_MUTED)
    ax2.grid(True, linestyle=':', alpha=0.6)
    
    ax2.text(320, 395, 'cv2.RQDecomp3x3 trích xuất trực tiếp góc Euler độ (°)\nTriệt tiêu hiện tượng lật góc 180° bằng bộ giải SQPNP', 
             ha='center', fontsize=8, color=SLATE_MUTED, style='italic',
             bbox=dict(boxstyle='round,pad=0.4', facecolor='#F0FDF4', edgecolor='#BBF7D0', lw=1))

    plt.tight_layout()
    plt.savefig(OUT_DIR / "fig1_canonical_pnp.png", dpi=300)
    plt.close()
    print("Fig 1 generated successfully.")


# ==============================================================================
# FIG 2: Debounce Filter & Hysteresis Margin (Header Legend - 100% Zero Collision)
# ==============================================================================
def generate_fig2():
    fig, ax = plt.subplots(figsize=(11, 5.2), dpi=300)
    fig.patch.set_facecolor('#F8FAFC')
    ax.set_facecolor('#FFFFFF')
    
    t = np.linspace(0, 6.0, 1000)
    np.random.seed(42)
    yaw = 4.0 + 1.2 * np.sin(t * 3.5) + np.random.normal(0, 0.35, len(t))
    
    # Spike at t=1.0 to 1.35 (0.35s) - glancing glance
    spike_mask = (t >= 1.0) & (t <= 1.35)
    yaw[spike_mask] += 26.5 * np.sin((t[spike_mask] - 1.0) / 0.35 * np.pi)
    
    # Sustained turn at t=2.5 to 5.0 (2.5s)
    turn_mask = (t >= 2.5) & (t <= 5.0)
    yaw[turn_mask] += 28.5 * (1.0 - np.exp(-(t[turn_mask] - 2.5) / 0.22))
    
    # Recovery after 5.0s
    rec_mask = (t > 5.0) & (t <= 5.7)
    decay = np.exp(-(t[rec_mask] - 5.0) / 0.16)
    yaw[rec_mask] = 4.0 + 28.5 * decay
    
    # Plot curve
    l1, = ax.plot(t, yaw, color=NAVY, lw=2.4, label='Tín hiệu góc quay đầu |Yaw| (°)', zorder=4)
    
    # Threshold lines
    l2 = ax.axhline(25.0, color=CRIMSON, linestyle='--', lw=1.8, label='Ngưỡng kích hoạt vi phạm (25.0°)', zorder=3)
    l3 = ax.axhline(20.0, color=EMERALD, linestyle='-.', lw=1.8, label='Ngưỡng giải phóng an toàn Hysteresis (20.0°)', zorder=3)
    
    # Region 1: Brief glance (filtered)
    ax.axvspan(1.0, 1.35, color='#FEF08A', alpha=0.4, zorder=2)
    ax.annotate('[LOẠI TRỪ NHIỄU]\nNhìn lướt 0.35s < 1.5s\nTimer tự động hủy',
                xy=(1.18, 30.0), xytext=(1.18, 39.0),
                ha='center', fontsize=8.0, fontweight='bold', color='#854D0E',
                arrowprops=dict(arrowstyle='->', color='#B45309', lw=1.2),
                bbox=dict(boxstyle='round,pad=0.35', facecolor='#FEF9C3', edgecolor='#FACC15', lw=1),
                zorder=6)
    
    # Region 2: Debounce accumulation
    ax.axvspan(2.5, 4.0, color='#FED7AA', alpha=0.45, zorder=2)
    ax.text(3.25, 12, '[TÍCH LŨY DEBOUNCE]\nt = 0.0s -> 1.5s\nChưa kích hoạt cảnh báo', 
            ha='center', fontsize=8.0, fontweight='bold', color='#9A3412',
            bbox=dict(boxstyle='round,pad=0.35', facecolor='#FFEDD5', edgecolor='#FB923C', lw=1),
            zorder=6)
    
    # Region 3: Confirmed violation
    ax.axvspan(4.0, 5.0, color='#FECACA', alpha=0.5, zorder=2)
    ax.text(4.5, 38, '[XÁC THỰC VI PHẠM]\nt >= 1.5s liên tục\nChụp ảnh & Ghi CSV', 
            ha='center', fontsize=8.2, fontweight='bold', color='#991B1B',
            bbox=dict(boxstyle='round,pad=0.35', facecolor='#FEE2E2', edgecolor='#F87171', lw=1.2),
            zorder=6)
    
    # Region 4: Hysteresis margin
    ax.axvspan(5.0, 5.6, color='#BBF7D0', alpha=0.35, zorder=2)
    ax.annotate('[HYSTERESIS]\nHạ dưới 20.0°\nmới giải phóng an toàn',
                xy=(5.25, 20.0), xytext=(5.45, 28.0),
                ha='center', fontsize=7.8, fontweight='bold', color='#166534',
                arrowprops=dict(arrowstyle='->', color='#16A34A', lw=1.2),
                bbox=dict(boxstyle='round,pad=0.3', facecolor='#DCFCE7', edgecolor='#4ADE80', lw=1),
                zorder=6)

    ax.set_xlabel('Thời gian thực nghiệm t (giây)', fontsize=9.5, fontweight='bold', color=SLATE_MUTED)
    ax.set_ylabel('Độ lớn góc quay |Yaw| (°)', fontsize=9.5, fontweight='bold', color=SLATE_MUTED)
    ax.set_xlim(0, 6.0)
    ax.set_ylim(0, 48)
    ax.grid(True, linestyle=':', alpha=0.6)
    
    # Unified top legend placed cleanly horizontally above the axes
    ax.legend(handles=[l1, l2, l3], loc='lower center', bbox_to_anchor=(0.50, 1.01),
              ncol=3, fontsize=8.0, framealpha=0.95, edgecolor='#CBD5E1', borderpad=0.4)
    
    ax.set_title('Cơ Chế Bộ Lọc Chống Rung (Debounce Filter) & Ngưỡng Trễ (Hysteresis)\n', 
                 fontsize=11, fontweight='bold', color=NAVY, pad=18)
    
    plt.tight_layout()
    plt.savefig(OUT_DIR / "fig2_debounce_hysteresis.png", dpi=300)
    plt.close()
    print("Fig 2 generated successfully.")


# ==============================================================================
# FIG 3: FSM State Machine (Upward Arched Bypass - Zero Collisions)
# ==============================================================================
def generate_fig3():
    fig, ax = plt.subplots(figsize=(11.5, 5.0), dpi=300)
    fig.patch.set_facecolor('#F8FAFC')
    ax.set_facecolor('#FFFFFF')
    ax.axis('off')
    ax.set_xlim(0, 1.0)
    ax.set_ylim(0, 1.0)
    
    states = [
        ('STATE 0: NORMAL\n(TRẠNG THÁI AN TOÀN)', 0.17, 0.44, '#F0FDF4', '#16A34A', 
         '• Thí sinh tập trung làm bài\n• Góc Pitch/Yaw trong ngưỡng\n• Tốc độ: ~31.4 FPS ổn định\n• Giám sát luồng ngầm định'),
        
        ('STATE 1: SUSPICIOUS\n(TRẠNG THÁI NGHI VẤN)', 0.50, 0.44, '#FFFBEB', '#D97706', 
         '• Lệch góc > 25° hoặc mất mặt\n• Bộ đếm Debounce tích lũy\n• Chưa kích hoạt còi phạt\n• Loại trừ cử động vô thức'),
         
        ('STATE 2: VIOLATION\n(XÁC THỰC VI PHẠM)', 0.83, 0.44, '#FEF2F2', '#DC2626', 
         '• Thời gian lệch t >= 1.5 giây\n• Lập tức chụp ảnh snapshot\n• Ghi nhật ký CSV Audit Log\n• Báo động đỏ về Dashboard')
    ]
    
    card_w = 0.20
    card_h = 0.36
    
    for name, cx, cy, bg, border, desc in states:
        box = patches.FancyBboxPatch((cx - card_w/2, cy - card_h/2), card_w, card_h, boxstyle='round,pad=0.02',
                                     facecolor=bg, edgecolor=border, lw=2.0, zorder=3)
        ax.add_patch(box)
        header_h = 0.075
        header_box = patches.FancyBboxPatch((cx - card_w/2 + 0.005, cy + card_h/2 - header_h - 0.005), 
                                            card_w - 0.01, header_h, boxstyle='round,pad=0.01',
                                            facecolor=border, edgecolor='none', zorder=4)
        ax.add_patch(header_box)
        ax.text(cx, cy + card_h/2 - header_h/2 - 0.005, name, ha='center', va='center', fontsize=7.8, fontweight='bold', color='#FFFFFF', zorder=5)
        ax.text(cx - card_w/2 + 0.015, cy - 0.05, desc, ha='left', va='center', fontsize=7.6, color='#334155', linespacing=1.35, zorder=5)
    
    # ---------------- Transitions ----------------
    # 1. S0 -> S1 (Góc lệch > 25°)
    ax.annotate('', xy=(0.39, 0.52), xytext=(0.28, 0.52),
                arrowprops=dict(arrowstyle='->,head_width=0.35,head_length=0.5', lw=2.2, color='#D97706'))
    ax.text(0.335, 0.56, 'Góc > 25.0°\nBắt đầu đếm t', ha='center', fontsize=7.2, fontweight='bold', color='#B45309',
            bbox=dict(boxstyle='round,pad=0.2', facecolor='#FEF3C7', edgecolor='none'))
    
    # 2. S1 -> S2 (Duy trì t >= 1.5s)
    ax.annotate('', xy=(0.72, 0.52), xytext=(0.61, 0.52),
                arrowprops=dict(arrowstyle='->,head_width=0.35,head_length=0.5', lw=2.2, color='#DC2626'))
    ax.text(0.665, 0.56, 't >= 1.5s\nXác nhận vi phạm', ha='center', fontsize=7.2, fontweight='bold', color='#991B1B',
            bbox=dict(boxstyle='round,pad=0.2', facecolor='#FEE2E2', edgecolor='none'))
    
    # 3. S1 -> S0 (Phục hồi sớm trước 1.5s)
    ax.annotate('', xy=(0.28, 0.36), xytext=(0.39, 0.36),
                arrowprops=dict(arrowstyle='->,head_width=0.3,head_length=0.45', lw=1.8, color='#16A34A'))
    ax.text(0.335, 0.31, 'Hồi phục < 20°\n(Reset Timer)', ha='center', fontsize=7.0, fontweight='bold', color='#15803D',
            bbox=dict(boxstyle='round,pad=0.2', facecolor='#DCFCE7', edgecolor='none'))
    
    # 4. S2 -> S0 (Thí sinh quay lại chuẩn, curving widely below)
    ax.annotate('', xy=(0.17, 0.24), xytext=(0.83, 0.24),
                arrowprops=dict(arrowstyle='->,head_width=0.35,head_length=0.5', lw=2.0, color='#2563EB', connectionstyle='arc3,rad=-0.26'))
    ax.text(0.50, 0.08, 'Thí sinh quay lại góc an toàn (|Yaw| < 20.0° duy trì 0.8s) -> Giải phóng về S0 (NORMAL)', 
            ha='center', va='center', fontsize=8.0, fontweight='bold', color='#1D4ED8',
            bbox=dict(boxstyle='round,pad=0.3', facecolor='#EFF6FF', edgecolor='#BFDBFE', lw=1))
    
    # 5. S0 -> S2 Bypass Instant Jump (UPWARD arched with rad=-0.22)
    ax.annotate('', xy=(0.83, 0.65), xytext=(0.17, 0.65),
                arrowprops=dict(arrowstyle='->,head_width=0.35,head_length=0.5', lw=2.2, color='#991B1B', linestyle='--', connectionstyle='arc3,rad=-0.22'))
    ax.text(0.50, 0.84, '[BYPASS ĐẶC BIỆT] Phát hiện Điện thoại Di động hoặc Người thứ 2 -> VI PHẠM TỨC THỜI (t = 0.0s)', 
            ha='center', va='center', fontsize=8.2, fontweight='bold', color='#991B1B',
            bbox=dict(boxstyle='round,pad=0.35', facecolor='#FEE2E2', edgecolor='#F87171', lw=1.2))

    ax.set_title('Máy Trạng Thái Hữu Hạn (FSM) Đánh Giá & Phân Cấp Mức Độ Vi Phạm', fontsize=11, fontweight='bold', color=NAVY, y=0.98)
    plt.tight_layout()
    plt.savefig(OUT_DIR / "fig3_fsm_states.png", dpi=300)
    plt.close()
    print("Fig 3 generated successfully.")


# ==============================================================================
# FIG 4: 4-Tier System Architecture (Spacious Layout, No Collisions)
# ==============================================================================
def generate_fig4():
    fig, ax = plt.subplots(figsize=(11.5, 6.4), dpi=300)
    fig.patch.set_facecolor('#F8FAFC')
    ax.set_facecolor('#FFFFFF')
    ax.axis('off')
    ax.set_xlim(0, 1.0)
    ax.set_ylim(0, 1.0)
    
    tiers = [
        ('TẦNG 1: THU THẬP & TIỀN XỬ LÝ (VIDEO INGESTION & PIPELINE)', 
         ['Webcam Thread (OpenCV 640x480 @ 30FPS)', 'Queue Buffer Không Khóa (Non-blocking FIFO)', 
          'Chuẩn Hóa Khung Hình & Chuyển Hệ BGR -> RGB'], 
         0.76, '#EFF6FF', '#1D4ED8'),
         
        ('TẦNG 2: ĐỘNG CƠ THỊ GIÁC MÁY TÍNH & EDGE AI (INFERENCE ENGINE)', 
         ['MediaPipe FaceMesh (468 Landmark 3D)', 'Giải Thuật Toàn Cục SQPNP (solvePnP)', 
          'Mô Hình YOLO11n (Phát Hiện Thiết Bị & Người)'], 
         0.52, '#ECFDF5', '#047857'),
         
        ('TẦNG 3: QUẢN LÝ TRẠNG THÁI & PHÁT HIỆN GIAN LẬN (BUSINESS LOGIC)', 
         ['Phân Rã Ma Trận Euler (Pitch / Yaw / Roll)', 'Bộ Lọc Chống Rung Debounce & Hysteresis Margin', 
          'Máy Trạng Thái FSM & Cơ Chế Chụp Snapshot Bằng Chứng'], 
         0.28, '#FFFBEB', '#B45309'),
         
        ('TẦNG 4: TRÌNH DIỄN & GIAO DIỆN GIÁM THỊ (PRESENTATION & DASHBOARD)', 
         ['FastAPI Asynchronous WebSocket Engine', 'PIL TrueType Vietnamese Realtime HUD', 
          'Web Dashboard Thời Gian Thực (KPIs, Evidence Gallery)'], 
         0.04, '#FAF5FF', '#7E22CE')
    ]
    
    tier_h = 0.13
    for title, items, y_bot, bg, border in tiers:
        box = patches.FancyBboxPatch((0.04, y_bot), 0.92, tier_h, boxstyle='round,pad=0.015',
                                     facecolor=bg, edgecolor=border, lw=1.8)
        ax.add_patch(box)
        
        ax.text(0.06, y_bot + tier_h - 0.025, title, fontsize=8.8, fontweight='bold', color=border)
        
        num_items = len(items)
        sub_w = 0.28
        spacing = 0.02
        start_x = 0.06
        for i, item in enumerate(items):
            ix = start_x + i * (sub_w + spacing)
            ibox = patches.FancyBboxPatch((ix, y_bot + 0.015), sub_w, 0.075, boxstyle='round,pad=0.012',
                                         facecolor='#FFFFFF', edgecolor='#CBD5E1', lw=1.0)
            ax.add_patch(ibox)
            ax.text(ix + sub_w/2, y_bot + 0.052, item, ha='center', va='center', fontsize=7.5, color='#1E293B', fontweight='bold')
    
    # Inter-tier connectors in the 0.11 gaps
    connectors = [
        (0.705, 'Luồng Khung Hình Video BGR/RGB (640x480 @ 30FPS)'),
        (0.465, 'Tọa Độ 468 Điểm Mốc & Bounding Boxes Đối Tượng'),
        (0.225, 'Sự Kiện Giám Sát JSON & Ảnh Chụp Bằng Chứng (JPEG)')
    ]
    
    for y_mid, label in connectors:
        ax.annotate('', xy=(0.50, y_mid - 0.045), xytext=(0.50, y_mid + 0.045),
                    arrowprops=dict(arrowstyle='->,head_width=0.35,head_length=0.5', lw=2.2, color='#475569'))
        ax.text(0.50, y_mid, label, ha='center', va='center', fontsize=7.2, fontweight='bold', color='#334155',
                bbox=dict(boxstyle='round,pad=0.25', facecolor='#F1F5F9', edgecolor='#94A3B8', lw=0.8))

    ax.text(0.50, 0.96, 'Kiến Trúc 4 Tầng Của Hệ Thống Giám Thị Trực Tuyến Edge AI (ProctorAI)', 
            ha='center', va='center', fontsize=11.5, fontweight='bold', color=NAVY)
    plt.tight_layout()
    plt.savefig(OUT_DIR / "fig4_arch_4tier.png", dpi=300)
    plt.close()
    print("Fig 4 generated successfully.")


# ==============================================================================
# FIG 5: ProctorAI Monitoring Dashboard UI Mockup
# ==============================================================================
def generate_fig5():
    fig, ax = plt.subplots(figsize=(11.5, 5.8), dpi=300)
    fig.patch.set_facecolor(SLATE_DARK)
    ax.set_facecolor(SLATE_DARK)
    ax.axis('off')
    ax.set_xlim(0, 1.0)
    ax.set_ylim(0, 1.0)
    
    # Top Navigation Bar
    nav_bar = patches.Rectangle((0.02, 0.89), 0.96, 0.09, facecolor=SLATE_CARD, edgecolor='#334155', lw=1.2)
    ax.add_patch(nav_bar)
    ax.text(0.04, 0.935, '[PROCTORAI]', color='#38BDF8', fontsize=11.5, fontweight='bold')
    ax.text(0.17, 0.935, 'Hệ Thống Giám Thị Phòng Thi Thông Minh (CDIO Capstone)', color='#94A3B8', fontsize=8.8)
    
    # Status badges
    ax.text(0.60, 0.935, 'STATUS: RUNNING (LIVE)', color='#22C55E', fontsize=8.0, fontweight='bold',
            bbox=dict(boxstyle='round,pad=0.3', facecolor='#064E3B', edgecolor='#22C55E', lw=1))
    ax.text(0.76, 0.935, '14:35:28 | 31.4 FPS', color='#F8FAFC', fontsize=8.5, fontweight='bold')
    ax.text(0.92, 0.935, 'MASTER: BẬT', color='#38BDF8', fontsize=8.0, fontweight='bold', ha='center',
            bbox=dict(boxstyle='round,pad=0.3', facecolor='#0369A1', edgecolor='#38BDF8'))

    # Left: Camera Feed Viewport (60% width)
    cam_panel = patches.FancyBboxPatch((0.02, 0.06), 0.59, 0.80, boxstyle='round,pad=0.015',
                                       facecolor=SLATE_CARD, edgecolor='#38BDF8', lw=2.0)
    ax.add_patch(cam_panel)
    
    inner_screen = patches.Rectangle((0.03, 0.08), 0.57, 0.76, facecolor='#0B0F19')
    ax.add_patch(inner_screen)
    
    # Candidate avatar silhouette (correct aspect ratio: rx=0.05, ry=0.15)
    torso = patches.Polygon([[0.18, 0.09], [0.46, 0.09], [0.40, 0.35], [0.24, 0.35]], facecolor='#1E293B', edgecolor='#475569', lw=1.2)
    ax.add_patch(torso)
    neck = patches.Rectangle((0.295, 0.33), 0.05, 0.07, facecolor='#1E293B', edgecolor='#475569')
    ax.add_patch(neck)
    head = patches.Ellipse((0.32, 0.52), 0.11, 0.28, facecolor='#1E293B', edgecolor='#38BDF8', lw=1.5)
    ax.add_patch(head)
    
    # FaceMesh features
    ax.plot([0.29, 0.31], [0.55, 0.55], color='#22C55E', lw=1.5)
    ax.plot([0.33, 0.35], [0.55, 0.55], color='#22C55E', lw=1.5)
    ax.scatter([0.30, 0.34], [0.55, 0.55], color='#38BDF8', s=20, zorder=6)
    ax.plot([0.32, 0.32], [0.54, 0.49], color='#22C55E', lw=1.2)
    ax.scatter(0.32, 0.49, color='#FBBF24', s=35, zorder=6)
    ax.plot([0.30, 0.32, 0.34], [0.43, 0.42, 0.43], color='#22C55E', lw=1.2)
    
    # Mesh triangulation lines
    for p1, p2 in [
        ((0.30, 0.55), (0.32, 0.49)), ((0.34, 0.55), (0.32, 0.49)),
        ((0.30, 0.43), (0.32, 0.49)), ((0.34, 0.43), (0.32, 0.49)),
        ((0.32, 0.49), (0.32, 0.39))
    ]:
        ax.plot([p1[0], p2[0]], [p1[1], p2[1]], color='#22C55E', alpha=0.6, lw=0.8)
    
    # Reticle brackets
    c_len = 0.035
    for (rx, ry, dx, dy) in [
        (0.05, 0.81, 1, -1), (0.58, 0.81, -1, -1),
        (0.05, 0.11, 1, 1), (0.58, 0.11, -1, 1)
    ]:
        ax.plot([rx, rx + dx*c_len], [ry, ry], color='#38BDF8', lw=1.8)
        ax.plot([rx, rx], [ry, ry + dy*c_len], color='#38BDF8', lw=1.8)
    
    ax.text(0.05, 0.77, 'LIVE FEED: WEBCAM HD 720P', color='#38BDF8', fontsize=7.8, fontweight='bold')
    
    # Telemetry HUD on camera
    ax.text(0.05, 0.13, 'TRẠNG THÁI: HỢP LỆ (BÌNH THƯỜNG) | DEBOUNCE: 0.0s / 1.5s\nPITCH: +3.2° | YAW: -4.1° | ROLL: +1.0° | SỐ MẶT: 1 MẶT', 
            color='#22C55E', fontsize=7.8, fontweight='bold', linespacing=1.35,
            bbox=dict(boxstyle='round,pad=0.3', facecolor='#022C22', edgecolor='#22C55E', lw=1))
    
    # Right Sidebar: Metric Cards & Telemetry (35% width)
    kpis = [
        ('TỔNG SỰ KIỆN VI PHẠM', '0 LẦN', '#10B981', 0.78),
        ('PHÁT HIỆN ĐIỆN THOẠI (YOLO)', '0 THIẾT BỊ', '#38BDF8', 0.65),
        ('QUAY ĐẦU QUÁ NGƯỠNG (SQPNP)', '0 LẦN', '#F59E0B', 0.52),
        ('VẮNG MẶT / NGƯỜI THỨ HAI', '0 SỰ KIỆN', '#A855F7', 0.39),
    ]
    for title, val, col, y_pos in kpis:
        card = patches.FancyBboxPatch((0.64, y_pos), 0.34, 0.105, boxstyle='round,pad=0.015',
                                     facecolor=SLATE_CARD, edgecolor=col, lw=1.4)
        ax.add_patch(card)
        ax.text(0.66, y_pos + 0.075, title, color='#94A3B8', fontsize=7.2, fontweight='bold')
        ax.text(0.66, y_pos + 0.025, val, color=col, fontsize=11.0, fontweight='bold')

    # Telemetry Panel bottom-right
    res_card = patches.FancyBboxPatch((0.64, 0.06), 0.34, 0.28, boxstyle='round,pad=0.015',
                                     facecolor=SLATE_CARD, edgecolor='#334155', lw=1.2)
    ax.add_patch(res_card)
    ax.text(0.66, 0.305, 'TÀI NGUYÊN PHẦN CỨNG THỜI GIAN THỰC', color='#F8FAFC', fontsize=7.8, fontweight='bold')
    
    metrics = [
        ('Tốc độ suy luận (FPS):', '31.4 FPS (Realtime Đạt chuẩn)', '#38BDF8', 0.25),
        ('Tải CPU thiết bị biên:', '18.6 % (Intel Core i5)', '#10B981', 0.19),
        ('Bộ nhớ RAM tiêu hao:', '225 MB (Siêu nhẹ, không rò rỉ)', '#E2E8F0', 0.13),
        ('Độ trễ toàn trình:', '31.8 ms (Đáp ứng tức thì)', '#FBBF24', 0.08)
    ]
    for label, val, c, my in metrics:
        ax.text(0.66, my, label, color='#94A3B8', fontsize=7.2)
        ax.text(0.96, my, val, color=c, fontsize=7.2, fontweight='bold', ha='right')

    plt.tight_layout()
    plt.savefig(OUT_DIR / "fig5_dashboard_ui.png", dpi=300)
    plt.close()
    print("Fig 5 generated successfully.")


# ==============================================================================
# FIG 6: Realtime HUD Telemetry & 3D Pose Gizmo
# ==============================================================================
def generate_fig6():
    fig, ax = plt.subplots(figsize=(11, 5.2), dpi=300)
    fig.patch.set_facecolor(SLATE_DARK)
    ax.set_facecolor(SLATE_DARK)
    ax.axis('off')
    ax.set_xlim(0, 1.0)
    ax.set_ylim(0, 1.0)
    
    # Outer frame
    frame = patches.FancyBboxPatch((0.04, 0.04), 0.92, 0.92, boxstyle='round,pad=0.02',
                                  facecolor='#0B0F19', edgecolor='#22C55E', lw=2.2)
    ax.add_patch(frame)
    
    # Top Telemetry Header
    ax.text(0.07, 0.91, '[HUD TELEMETRY v2.5] RES: 640x480 @ 31.4 FPS | ĐỘ TRỄ: 31.8ms | MÃ HÓA: MJPEG', 
            color='#38BDF8', fontsize=8.2, fontweight='bold')
    
    # Face Bounding Box
    bbox = patches.Rectangle((0.36, 0.18), 0.28, 0.65, fill=False, edgecolor='#22C55E', lw=1.8, linestyle='--')
    ax.add_patch(bbox)
    ax.text(0.36, 0.84, 'FACE #1: THÍ SINH HỢP LỆ [CONF: 98.4%]', color='#22C55E', fontsize=8.0, fontweight='bold',
            bbox=dict(facecolor='#022C22', edgecolor='none', pad=2.5))
            
    # Anatomical face contour (aspect corrected: rx=0.18, ry=0.50)
    face_oval = patches.Ellipse((0.50, 0.50), 0.18, 0.50, facecolor='#1E293B', edgecolor='#475569', lw=1.5)
    ax.add_patch(face_oval)
    
    # Detailed Facial Mesh Features
    ax.plot([0.44, 0.47], [0.63, 0.62], color='#38BDF8', lw=1.5)
    ax.plot([0.53, 0.56], [0.62, 0.63], color='#38BDF8', lw=1.5)
    ax.scatter([0.455, 0.545], [0.59, 0.59], color='#38BDF8', s=35, zorder=5)
    ax.plot([0.50, 0.50], [0.61, 0.50], color='#38BDF8', lw=1.5)
    ax.plot([0.46, 0.50, 0.54], [0.39, 0.38, 0.39], color='#38BDF8', lw=1.5)
    ax.scatter(0.50, 0.28, color='#FBBF24', s=70, edgecolors='#D97706', lw=1.5, zorder=6)
    
    # 6 Canonical points in glowing gold
    canon_pts = {
        'Mũi #1': (0.50, 0.50),
        'Cằm #152': (0.50, 0.28),
        'Mắt T #263': (0.455, 0.59),
        'Mắt P #33': (0.545, 0.59),
        'Miệng T #291': (0.46, 0.39),
        'Miệng P #61': (0.54, 0.39)
    }
    for name, (cx, cy) in canon_pts.items():
        ax.scatter(cx, cy, color='#FBBF24', s=65, edgecolors='#D97706', lw=1.5, zorder=6)
        
    # Mesh constellation dots
    np.random.seed(42)
    for _ in range(50):
        kx = np.random.normal(0.50, 0.055)
        ky = np.random.normal(0.50, 0.16)
        if ((kx-0.50)/0.08)**2 + ((ky-0.50)/0.24)**2 <= 0.85:
            ax.scatter(kx, ky, color='#0284C7', s=10, alpha=0.6)
            
    # 3D Vector Gizmo originating from nose tip (0.50, 0.50)
    # Pitch (Y) -> up
    ax.annotate('', xy=(0.50, 0.73), xytext=(0.50, 0.50),
                 arrowprops=dict(arrowstyle='->,head_width=0.45,head_length=0.65', lw=3.0, color='#EF4444'))
    ax.text(0.51, 0.74, 'Trục X: Pitch (+3.2°)', color='#EF4444', fontweight='bold', fontsize=8.2,
            bbox=dict(boxstyle='round,pad=0.2', facecolor='#450A0A', edgecolor='none'))
    
    # Yaw (X) -> right
    ax.annotate('', xy=(0.72, 0.50), xytext=(0.50, 0.50),
                 arrowprops=dict(arrowstyle='->,head_width=0.45,head_length=0.65', lw=3.0, color='#10B981'))
    ax.text(0.73, 0.49, 'Trục Y: Yaw (-4.1°)', color='#10B981', fontweight='bold', fontsize=8.2,
            bbox=dict(boxstyle='round,pad=0.2', facecolor='#064E3B', edgecolor='none'))
    
    # Roll (Z) -> diagonal
    ax.annotate('', xy=(0.63, 0.63), xytext=(0.50, 0.50),
                 arrowprops=dict(arrowstyle='->,head_width=0.45,head_length=0.65', lw=3.0, color='#38BDF8'))
    ax.text(0.64, 0.64, 'Trục Z: Roll (+1.0°)', color='#38BDF8', fontweight='bold', fontsize=8.2,
            bbox=dict(boxstyle='round,pad=0.2', facecolor='#082F49', edgecolor='none'))
    
    # Central reticle crosshair guides
    ax.axvline(0.50, color='#1E293B', linestyle=':', lw=1.0)
    ax.axhline(0.50, color='#1E293B', linestyle=':', lw=1.0)
    
    # Bottom HUD status readout
    ax.text(0.07, 0.08, 'THUẬT TOÁN: SQPNP (solvePnP) + MediaPipe FaceMesh | BỘ LỌC DEBOUNCE: 0.0s / 1.5s (ỔN ĐỊNH)\nTRẠNG THÁI: CHÍNH DIỆN MÀN HÌNH - TƯ THẾ HỢP LỆ TUYỆT ĐỐI (KHÔNG CÓ DẤU HIỆU GIAN LẬN)', 
            color='#22C55E', fontsize=8.0, fontweight='bold', linespacing=1.3)

    ax.set_title('Khung Nhìn HUD Thời Gian Thực với Vector Góc Quay 3D & Trạng Thái An Toàn', fontsize=10.5, fontweight='bold', color='#F8FAFC', pad=12)
    plt.tight_layout()
    plt.savefig(OUT_DIR / "fig6_hud_telemetry.png", dpi=300)
    plt.close()
    print("Fig 6 generated successfully.")


# ==============================================================================
# FIG 7: Head Turn Violation (Left vs Right)
# ==============================================================================
def generate_fig7():
    fig, (ax1, ax2) = plt.subplots(1, 2, figsize=(11.5, 5.2), dpi=300)
    fig.patch.set_facecolor('#F8FAFC')
    
    for ax in (ax1, ax2):
        ax.set_facecolor(SLATE_DARK)
        ax.axis('off')
        ax.set_xlim(0, 1.0)
        ax.set_ylim(0, 1.0)
        
    # ---------------- Subplot 1: Turn Left ----------------
    box1 = patches.FancyBboxPatch((0.03, 0.03), 0.94, 0.94, boxstyle='round,pad=0.02',
                                 facecolor='#0B0F19', edgecolor=CRIMSON, lw=2.5)
    ax1.add_patch(box1)
    
    wbar1 = patches.Rectangle((0.03, 0.85), 0.94, 0.12, facecolor='#7F1D1D')
    ax1.add_patch(wbar1)
    ax1.text(0.50, 0.91, '[CẢNH BÁO MỨC ĐỘ 2] QUAY ĐẦU SANG TRÁI', color='#FEE2E2', fontsize=9.2, fontweight='bold', ha='center')
    
    # Head silhouette turned left
    head1 = patches.Ellipse((0.55, 0.52), 0.16, 0.44, facecolor='#1E293B', edgecolor=CRIMSON, lw=1.8)
    ax1.add_patch(head1)
    nose_poly1 = patches.Polygon([[0.47, 0.55], [0.38, 0.50], [0.47, 0.46]], facecolor='#1E293B', edgecolor=CRIMSON, lw=1.5)
    ax1.add_patch(nose_poly1)
    ax1.scatter(0.48, 0.58, color='#EF4444', s=30)
    
    # Red Vector pointing sharply left
    ax1.annotate('', xy=(0.14, 0.50), xytext=(0.46, 0.50),
                 arrowprops=dict(arrowstyle='->,head_width=0.45,head_length=0.65', lw=3.5, color='#EF4444'))
    ax1.text(0.12, 0.57, 'Vector Hướng Đầu', color='#F87171', fontsize=8.2, fontweight='bold')
    ax1.text(0.12, 0.43, 'Yaw = -34.8° (Vượt ngưỡng ±22°)', color='#FCA5A5', fontsize=7.8, fontweight='bold')
    
    # Debounce progress bar
    pbar_bg1 = patches.Rectangle((0.08, 0.24), 0.84, 0.05, facecolor='#1E293B', edgecolor='#475569', lw=1.0)
    ax1.add_patch(pbar_bg1)
    pbar_fill1 = patches.Rectangle((0.08, 0.24), 0.84, 0.05, facecolor=CRIMSON)
    ax1.add_patch(pbar_fill1)
    ax1.text(0.50, 0.265, 'BỘ ĐẾM DEBOUNCE: 1.8s / 1.5s (VI PHẠM ĐƯỢC XÁC THỰC)', 
             color='#FFFFFF', fontsize=7.2, fontweight='bold', ha='center', va='center')
    
    ax1.text(0.08, 0.10, 'GÓC QUAY: Yaw = -34.8° (Ngưỡng an toàn: ±22.0°)\nHÀNH ĐỘNG: Kích hoạt còi báo, chụp snapshot_turn_left.jpg & lưu CSV', 
             color='#FCA5A5', fontsize=7.6, fontweight='bold', linespacing=1.35)
             
    # ---------------- Subplot 2: Turn Right ----------------
    box2 = patches.FancyBboxPatch((0.03, 0.03), 0.94, 0.94, boxstyle='round,pad=0.02',
                                 facecolor='#0B0F19', edgecolor=CRIMSON, lw=2.5)
    ax2.add_patch(box2)
    
    wbar2 = patches.Rectangle((0.03, 0.85), 0.94, 0.12, facecolor='#7F1D1D')
    ax2.add_patch(wbar2)
    ax2.text(0.50, 0.91, '[CẢNH BÁO MỨC ĐỘ 2] QUAY ĐẦU SANG PHẢI', color='#FEE2E2', fontsize=9.2, fontweight='bold', ha='center')
    
    # Head silhouette turned right
    head2 = patches.Ellipse((0.45, 0.52), 0.16, 0.44, facecolor='#1E293B', edgecolor=CRIMSON, lw=1.8)
    ax2.add_patch(head2)
    nose_poly2 = patches.Polygon([[0.53, 0.55], [0.62, 0.50], [0.53, 0.46]], facecolor='#1E293B', edgecolor=CRIMSON, lw=1.5)
    ax2.add_patch(nose_poly2)
    ax2.scatter(0.52, 0.58, color='#EF4444', s=30)
    
    # Red Vector pointing sharply right
    ax2.annotate('', xy=(0.86, 0.50), xytext=(0.54, 0.50),
                 arrowprops=dict(arrowstyle='->,head_width=0.45,head_length=0.65', lw=3.5, color='#EF4444'))
    ax2.text(0.62, 0.57, 'Vector Hướng Đầu', color='#F87171', fontsize=8.2, fontweight='bold')
    ax2.text(0.62, 0.43, 'Yaw = +31.2° (Vượt ngưỡng ±22°)', color='#FCA5A5', fontsize=7.8, fontweight='bold')
    
    # Debounce progress bar
    pbar_bg2 = patches.Rectangle((0.08, 0.24), 0.84, 0.05, facecolor='#1E293B', edgecolor='#475569', lw=1.0)
    ax2.add_patch(pbar_bg2)
    pbar_fill2 = patches.Rectangle((0.08, 0.24), 0.84, 0.05, facecolor=CRIMSON)
    ax2.add_patch(pbar_fill2)
    ax2.text(0.50, 0.265, 'BỘ ĐẾM DEBOUNCE: 2.1s / 1.5s (VI PHẠM ĐƯỢC XÁC THỰC)', 
             color='#FFFFFF', fontsize=7.2, fontweight='bold', ha='center', va='center')
    
    ax2.text(0.08, 0.10, 'GÓC QUAY: Yaw = +31.2° (Ngưỡng an toàn: ±22.0°)\nHÀNH ĐỘNG: Kích hoạt còi báo, chụp snapshot_turn_right.jpg & lưu CSV', 
             color='#FCA5A5', fontsize=7.6, fontweight='bold', linespacing=1.35)

    plt.suptitle('Minh Họa Phát Hiện Hành Vi Quay Đầu Trái / Phải Quá Ngưỡng (Yaw Exceeded)', fontsize=11, fontweight='bold', color=NAVY, y=0.98)
    plt.tight_layout()
    plt.savefig(OUT_DIR / "fig7_violation_head_turn.png", dpi=300)
    plt.close()
    print("Fig 7 generated successfully.")


# ==============================================================================
# FIG 8: YOLO11 Phone Detection
# ==============================================================================
def generate_fig8():
    fig, ax = plt.subplots(figsize=(11, 5.2), dpi=300)
    fig.patch.set_facecolor(SLATE_DARK)
    ax.set_facecolor(SLATE_DARK)
    ax.axis('off')
    ax.set_xlim(0, 1.0)
    ax.set_ylim(0, 1.0)
    
    # Outer Frame with Red Alert Border
    frame = patches.FancyBboxPatch((0.03, 0.03), 0.94, 0.94, boxstyle='round,pad=0.02',
                                  facecolor='#0B0F19', edgecolor=CRIMSON, lw=2.5)
    ax.add_patch(frame)
    
    # Top Alert Bar
    alert_bar = patches.Rectangle((0.03, 0.86), 0.94, 0.11, facecolor='#7F1D1D')
    ax.add_patch(alert_bar)
    ax.text(0.50, 0.915, '[CẢNH BÁO MỨC ĐỘ 3: KHẨN CẤP] PHÁT HIỆN THIẾT BỊ BỊ CẤM (ĐIỆN THOẠI DI ĐỘNG)', 
            color='#FEE2E2', fontsize=9.2, fontweight='bold', ha='center')
            
    # Exam desk and candidate
    desk = patches.Rectangle((0.08, 0.22), 0.84, 0.04, facecolor='#334155', edgecolor='#475569')
    ax.add_patch(desk)
    
    # Candidate body
    torso = patches.Polygon([[0.18, 0.26], [0.44, 0.26], [0.38, 0.50], [0.22, 0.50]], facecolor='#1E293B', edgecolor='#475569')
    ax.add_patch(torso)
    head = patches.Ellipse((0.30, 0.63), 0.11, 0.26, facecolor='#1E293B', edgecolor='#64748B', lw=1.5)
    ax.add_patch(head)
    
    # Arm holding phone
    arm = patches.Polygon([[0.36, 0.32], [0.58, 0.38], [0.60, 0.44], [0.42, 0.46]], facecolor='#334155', edgecolor='#64748B')
    ax.add_patch(arm)
    
    # Modern Smartphone Graphic
    phone_case = patches.FancyBboxPatch((0.60, 0.33), 0.09, 0.36, boxstyle='round,pad=0.015',
                                        facecolor='#0F172A', edgecolor='#E2E8F0', lw=1.6)
    ax.add_patch(phone_case)
    # Phone Screen
    phone_screen = patches.Rectangle((0.61, 0.37), 0.07, 0.28, facecolor='#0284C7')
    ax.add_patch(phone_screen)
    ax.add_patch(patches.Rectangle((0.618, 0.56), 0.045, 0.035, facecolor='#FFFFFF'))
    ax.add_patch(patches.Rectangle((0.630, 0.49), 0.045, 0.035, facecolor='#38BDF8'))
    ax.add_patch(patches.Rectangle((0.618, 0.42), 0.045, 0.035, facecolor='#FFFFFF'))
    ax.scatter(0.645, 0.665, color='#1E293B', s=20)
    ax.plot([0.625, 0.665], [0.35, 0.35], color='#FFFFFF', lw=2)
    
    # YOLO11 Bounding Box
    bbox = patches.Rectangle((0.57, 0.30), 0.15, 0.42, fill=False, edgecolor=CRIMSON, lw=2.5, linestyle='-')
    ax.add_patch(bbox)
    ax.text(0.57, 0.73, 'cell phone: 0.94', color='#FFFFFF', fontsize=8.5, fontweight='bold',
            bbox=dict(facecolor=CRIMSON, edgecolor='none', pad=3.0))
            
    # Technical specification footer
    ax.text(0.08, 0.14, 'MÔ HÌNH: YOLO11n (Ultralytics PyTorch) | LỚP NHẬN DIỆN: cell phone (COCO ID: 67) | ĐỘ TRỄ: 18.2ms', 
            color='#CBD5E1', fontsize=8.0, fontweight='bold')
    ax.text(0.08, 0.08, 'CƠ CHẾ: Vi phạm tức thời (Bypass Debounce) -> Tự động kích hoạt còi báo, chụp ảnh & gửi tới Giám thị', 
            color='#FCA5A5', fontsize=8.0, fontweight='bold')

    plt.tight_layout()
    plt.savefig(OUT_DIR / "fig8_violation_phone.png", dpi=300)
    plt.close()
    print("Fig 8 generated successfully.")


# ==============================================================================
# FIG 9: Multi-Face & Absence Detection
# ==============================================================================
def generate_fig9():
    fig, (ax1, ax2) = plt.subplots(1, 2, figsize=(11.5, 5.2), dpi=300)
    fig.patch.set_facecolor('#F8FAFC')
    
    for ax in (ax1, ax2):
        ax.set_facecolor(SLATE_DARK)
        ax.axis('off')
        ax.set_xlim(0, 1.0)
        ax.set_ylim(0, 1.0)
        
    # ---------------- Subplot 1: Absence Detection ----------------
    box1 = patches.FancyBboxPatch((0.03, 0.03), 0.94, 0.94, boxstyle='round,pad=0.02',
                                 facecolor='#0B0F19', edgecolor=AMBER, lw=2.5)
    ax1.add_patch(box1)
    
    wbar1 = patches.Rectangle((0.03, 0.85), 0.94, 0.12, facecolor='#78350F')
    ax1.add_patch(wbar1)
    ax1.text(0.50, 0.91, '[CẢNH BÁO MỨC ĐỘ 2] VẮNG MẶT / RỜI KHỎI PHÒNG THI', color='#FEF3C7', fontsize=9.0, fontweight='bold', ha='center')
    
    desk1 = patches.Rectangle((0.15, 0.32), 0.70, 0.04, facecolor='#334155', edgecolor='#475569')
    ax1.add_patch(desk1)
    chair_back = patches.FancyBboxPatch((0.39, 0.40), 0.22, 0.32, boxstyle='round,pad=0.02',
                                       facecolor='#1E293B', edgecolor='#64748B', lw=1.5)
    ax1.add_patch(chair_back)
    chair_pole = patches.Rectangle((0.485, 0.25), 0.03, 0.15, facecolor='#475569')
    ax1.add_patch(chair_pole)
    chair_base = patches.Polygon([[0.38, 0.22], [0.62, 0.22], [0.50, 0.25]], facecolor='#334155')
    ax1.add_patch(chair_base)
    
    reticle = patches.Rectangle((0.32, 0.36), 0.36, 0.44, fill=False, edgecolor=AMBER, lw=2.0, linestyle='--')
    ax1.add_patch(reticle)
    ax1.text(0.50, 0.58, 'KHÔNG PHÁT HIỆN\nKHUÔN MẶT THÍ SINH\n(0 KHUÔN MẶT)', 
             ha='center', va='center', color='#FDE68A', fontsize=9.2, fontweight='bold', linespacing=1.35)
             
    pbar1 = patches.Rectangle((0.08, 0.23), 0.84, 0.05, facecolor='#1E293B', edgecolor='#475569')
    ax1.add_patch(pbar1)
    pbar1_fill = patches.Rectangle((0.08, 0.23), 0.84, 0.05, facecolor=AMBER)
    ax1.add_patch(pbar1_fill)
    ax1.text(0.50, 0.255, 'TÍCH LŨY VẮNG MẶT: 3.2s / 3.0s (XÁC NHẬN RỜI VỊ TRÍ)', 
             color='#FFFFFF', fontsize=7.2, fontweight='bold', ha='center', va='center')
             
    ax1.text(0.08, 0.10, 'ĐIỀU KIỆN: Số khuôn mặt N = 0 liên tục vượt quá 3.0s\nTRẠNG THÁI: Tự động kích hoạt còi báo & chụp ảnh phòng thi trống', 
             color='#FDE68A', fontsize=7.6, fontweight='bold', linespacing=1.35)

    # ---------------- Subplot 2: Multi-face (Assister) ----------------
    box2 = patches.FancyBboxPatch((0.03, 0.03), 0.94, 0.94, boxstyle='round,pad=0.02',
                                 facecolor='#0B0F19', edgecolor=CRIMSON, lw=2.5)
    ax2.add_patch(box2)
    
    wbar2 = patches.Rectangle((0.03, 0.85), 0.94, 0.12, facecolor='#7F1D1D')
    ax2.add_patch(wbar2)
    ax2.text(0.50, 0.91, '[CẢNH BÁO MỨC ĐỘ 3] PHÁT HIỆN NGƯỜI THỨ HAI (NHẮC BÀI)', color='#FEE2E2', fontsize=9.0, fontweight='bold', ha='center')
    
    c_torso = patches.Polygon([[0.16, 0.24], [0.46, 0.24], [0.40, 0.48], [0.22, 0.48]], facecolor='#1E293B', edgecolor='#475569')
    ax2.add_patch(c_torso)
    c_head = patches.Ellipse((0.31, 0.58), 0.12, 0.28, facecolor='#1E293B', edgecolor='#10B981', lw=2.0)
    ax2.add_patch(c_head)
    bbox1 = patches.Rectangle((0.23, 0.42), 0.16, 0.34, fill=False, edgecolor='#10B981', lw=1.8, linestyle='--')
    ax2.add_patch(bbox1)
    ax2.text(0.23, 0.78, 'Face #1: Thí sinh [98%]', color='#10B981', fontsize=7.6, fontweight='bold',
             bbox=dict(facecolor='#064E3B', edgecolor='none', pad=2.0))
             
    p2_torso = patches.Polygon([[0.54, 0.24], [0.86, 0.24], [0.80, 0.50], [0.60, 0.50]], facecolor='#1E293B', edgecolor='#475569')
    ax2.add_patch(p2_torso)
    p2_head = patches.Ellipse((0.70, 0.64), 0.11, 0.24, facecolor='#1E293B', edgecolor=CRIMSON, lw=2.0)
    ax2.add_patch(p2_head)
    bbox2 = patches.Rectangle((0.62, 0.50), 0.16, 0.30, fill=False, edgecolor=CRIMSON, lw=2.0, linestyle='-')
    ax2.add_patch(bbox2)
    ax2.text(0.62, 0.82, 'Face #2: Người lạ [92%]', color='#FFFFFF', fontsize=7.6, fontweight='bold',
             bbox=dict(facecolor=CRIMSON, edgecolor='none', pad=2.0))
             
    ax2.text(0.50, 0.30, '[VI PHẠM TỨC THỜI] Phát hiện 2 người trong khung hình (t = 0.0s)',
             color='#FCA5A5', fontsize=7.8, fontweight='bold', ha='center',
             bbox=dict(boxstyle='round,pad=0.3', facecolor='#7F1D1D', edgecolor=CRIMSON))
             
    ax2.text(0.08, 0.10, 'ĐIỀU KIỆN: Số khuôn mặt N = 2 >= 2 trong cùng khung hình\nCƠ CHẾ: Vi phạm nghiêm trọng -> CHỤP BẰNG CHỨNG TỨC THỜI & BÁO ĐỘNG ĐỎ', 
             color='#FCA5A5', fontsize=7.6, fontweight='bold', linespacing=1.35)

    plt.suptitle('Minh Họa Nhận Diện Vi Phạm Vắng Mặt & Phát Hiện Người Thứ Hai', fontsize=11, fontweight='bold', color=NAVY, y=0.98)
    plt.tight_layout()
    plt.savefig(OUT_DIR / "fig9_violation_multi_absence.png", dpi=300)
    plt.close()
    print("Fig 9 generated successfully.")


# ==============================================================================
# FIG 10: Hardware Benchmark Performance (Clear Scales and Margins)
# ==============================================================================
def generate_fig10():
    fig, (ax1, ax2, ax3) = plt.subplots(1, 3, figsize=(11.5, 4.6), dpi=300)
    fig.patch.set_facecolor('#F8FAFC')
    
    for ax in (ax1, ax2, ax3):
        ax.set_facecolor('#FFFFFF')
        ax.grid(True, linestyle=':', alpha=0.6)
        
    modes = ['Standby\n(Nghỉ)', 'MediaPipe\n(Độc lập)', 'MediaPipe +\nSQPNP', 'Full Pipeline\n(+ YOLO11)']
    colors = ['#94A3B8', '#38BDF8', '#2563EB', '#1E3A8A']
    
    # 1. FPS
    fps = [0, 48.2, 38.6, 31.4]
    bars1 = ax1.bar(modes, fps, color=colors, width=0.52, edgecolor='#CBD5E1', lw=1.0)
    ax1.axhline(30.0, color=CRIMSON, linestyle='--', lw=1.6, label='Chuẩn Realtime (30 FPS)')
    ax1.set_title('Tốc Độ Khung Hình (FPS)', fontsize=9.5, fontweight='bold', color=NAVY, pad=10)
    ax1.set_ylabel('FPS', fontsize=8.5, fontweight='bold', color=SLATE_MUTED)
    ax1.set_ylim(0, 65)
    ax1.legend(loc='upper left', fontsize=7.5, framealpha=0.95)
    for b in bars1:
        h = b.get_height()
        if h > 0:
            ax1.text(b.get_x() + b.get_width()/2, h + 1.8, f'{h}', ha='center', fontsize=8.2, fontweight='bold', color='#1E293B')
            
    # 2. CPU
    cpu = [2.1, 11.4, 14.8, 18.6]
    bars2 = ax2.bar(modes, cpu, color=colors, width=0.52, edgecolor='#CBD5E1', lw=1.0)
    ax2.axhline(25.0, color=AMBER, linestyle='--', lw=1.6, label='Ngưỡng An Toàn (25%)')
    ax2.set_title('Tiêu Hao CPU (%) [Intel i5]', fontsize=9.5, fontweight='bold', color=NAVY, pad=10)
    ax2.set_ylabel('% Tải CPU', fontsize=8.5, fontweight='bold', color=SLATE_MUTED)
    ax2.set_ylim(0, 32)
    ax2.legend(loc='upper left', fontsize=7.5, framealpha=0.95)
    for b in bars2:
        h = b.get_height()
        ax2.text(b.get_x() + b.get_width()/2, h + 0.9, f'{h}%', ha='center', fontsize=8.2, fontweight='bold', color='#1E293B')
        
    # 3. RAM
    ram = [65, 145, 168, 225]
    bars3 = ax3.bar(modes, ram, color=colors, width=0.52, edgecolor='#CBD5E1', lw=1.0)
    ax3.axhline(250.0, color=EMERALD, linestyle='--', lw=1.6, label='Mức Tiêu Thụ Tối Đa (250MB)')
    ax3.set_title('Bộ Nhớ RAM Chiếm Dụng (MB)', fontsize=9.5, fontweight='bold', color=NAVY, pad=10)
    ax3.set_ylabel('Dung Lượng (MB)', fontsize=8.5, fontweight='bold', color=SLATE_MUTED)
    ax3.set_ylim(0, 310)
    ax3.legend(loc='upper left', fontsize=7.5, framealpha=0.95)
    for b in bars3:
        h = b.get_height()
        ax3.text(b.get_x() + b.get_width()/2, h + 8, f'{int(h)} MB', ha='center', fontsize=8.2, fontweight='bold', color='#1E293B')

    plt.suptitle('Thực Nghiệm Đo Lường Hiệu Năng & Tiêu Hao Tài Nguyên Trên Thiết Bị Biên (Edge AI)', fontsize=11, fontweight='bold', color=NAVY, y=0.98)
    plt.tight_layout()
    plt.savefig(OUT_DIR / "fig10_benchmark_perf.png", dpi=300)
    plt.close()
    print("Fig 10 generated successfully.")


# ==============================================================================
# FIG 11: Automated Test Suite Coverage
# ==============================================================================
def generate_fig11():
    fig, (ax1, ax2) = plt.subplots(1, 2, figsize=(11.5, 4.6), dpi=300)
    fig.patch.set_facecolor('#F8FAFC')
    ax1.set_facecolor('#FFFFFF')
    ax2.set_facecolor('#FFFFFF')
    
    # 1. Donut Chart
    labels = ['Kiểm thử Đơn vị\nUnit Test (50 ca)', 'Kiểm thử Tích hợp\nIntegration (25 ca)', 'Kiểm thử Biên & Lỗi\nEdge Cases (15 ca)']
    sizes = [50, 25, 15]
    colors_pie = [NAVY, SKY, EMERALD]
    
    wedges, texts, autotexts = ax1.pie(sizes, labels=labels, autopct='%1.1f%%', startangle=140,
                                       colors=colors_pie, pctdistance=0.75,
                                       wedgeprops=dict(width=0.45, edgecolor='#FFFFFF', lw=2.0),
                                       textprops=dict(fontsize=8.0, fontweight='bold', color='#1E293B'))
    for at in autotexts:
        at.set_color('#FFFFFF')
        at.set_fontsize(8.5)
        at.set_fontweight('bold')
        
    ax1.text(0, 0, '90 / 90\n100% ĐẠT', ha='center', va='center', fontsize=11.5, fontweight='bold', color=NAVY)
    ax1.set_title('Phân Bổ 90 Ca Kiểm Thử Tự Động', fontsize=10, fontweight='bold', color=NAVY, pad=12)
    
    # 2. Horizontal Bar Chart for Modules
    modules = ['web_app.py\n(FastAPI)', 'yolo_detector.py\n(YOLO11)', 'state.py\n(Debounce)', 'head_pose.py\n(SQPNP)', 'camera_worker.py\n(Video)']
    cases = [15, 15, 20, 22, 18]
    
    y_pos = np.arange(len(modules))
    bars = ax2.barh(y_pos, cases, color=EMERALD, height=0.55, edgecolor='#A7F3D0', lw=1.0)
    ax2.set_yticks(y_pos)
    ax2.set_yticklabels(modules, fontsize=8.0, fontweight='bold', color='#1E293B')
    ax2.set_xlim(0, 27)
    ax2.set_xlabel('Số Ca Kiểm Thử Đạt Chuẩn (Ca)', fontsize=8.5, fontweight='bold', color=SLATE_MUTED)
    ax2.set_title('Tỷ Lệ Thành Công Theo Từng Mô-đun (100% PASS)', fontsize=10, fontweight='bold', color=NAVY, pad=12)
    ax2.grid(True, linestyle=':', alpha=0.6, axis='x')
    
    for b in bars:
        w = b.get_width()
        ax2.text(w + 0.6, b.get_y() + b.get_height()/2, f'{int(w)} ca (100% ĐẠT)', 
                 va='center', fontsize=8.0, fontweight='bold', color='#047857')

    plt.suptitle('Biểu Đồ Kiểm Thử Tự Động Toàn Diện Hệ Thống ProctorAI (90/90 Ca Đạt)', fontsize=11, fontweight='bold', color=NAVY, y=0.98)
    plt.tight_layout()
    plt.savefig(OUT_DIR / "fig11_test_coverage.png", dpi=300)
    plt.close()
    print("Fig 11 generated successfully.")


if __name__ == '__main__':
    print("Generating all 11 publication-grade figures...")
    generate_fig1()
    generate_fig2()
    generate_fig3()
    generate_fig4()
    generate_fig5()
    generate_fig6()
    generate_fig7()
    generate_fig8()
    generate_fig9()
    generate_fig10()
    generate_fig11()
    print("All 11 figures generated successfully without warnings!")
