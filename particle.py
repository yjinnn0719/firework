"""
파티클 클래스 모듈
불꽃놀이 시뮬레이션을 위한 개별 파티클을 표현합니다.
"""

import numpy as np


class Particle:
    """불꽃놀이 파티클을 나타내는 클래스"""
    
    def __init__(self, x, y, vx, vy, color, lifetime, gravity=0.1):
        """
        파티클 초기화
        
        Parameters:
        -----------
        x, y : float
            파티클의 초기 위치
        vx, vy : float
            파티클의 초기 속도
        color : tuple
            RGB 색상 (0-255 범위)
        lifetime : float
            파티클의 수명 (프레임 수)
        gravity : float
            중력 가속도 (기본값: 0.1)
        """
        self.x = x
        self.y = y
        self.vx = vx
        self.vy = vy
        self.color = color
        self.lifetime = lifetime
        self.max_lifetime = lifetime
        self.gravity = gravity
        self.alpha = 1.0  # 투명도 (수명에 따라 감소)
        self.prev_x = x  # 이전 위치 (꼬리 효과용)
        self.prev_y = y
        self.air_resistance = 0.98  # 공기 저항 (속도 감쇠)
        self.trail_history = [(x, y)]  # 잔상 효과를 위한 위치 히스토리
        self.max_trail_length = 8  # 최대 잔상 길이
        
    def update(self):
        """
        파티클 상태 업데이트
        위치, 속도, 수명을 갱신합니다.
        """
        # 이전 위치 저장 (꼬리 효과용)
        self.prev_x = self.x
        self.prev_y = self.y
        
        # 공기 저항 적용 (속도 감쇠로 더 자연스러운 움직임)
        self.vx *= self.air_resistance
        self.vy *= self.air_resistance
        
        # 중력 적용
        self.vy -= self.gravity
        
        # 위치 업데이트
        self.x += self.vx
        self.y += self.vy
        
        # 잔상 히스토리 업데이트 (매 프레임마다 현재 위치 추가)
        self.trail_history.append((self.x, self.y))
        # 최대 길이 제한
        if len(self.trail_history) > self.max_trail_length:
            self.trail_history.pop(0)
        
        # 수명 감소
        self.lifetime -= 1
        
        # 부드러운 페이드아웃 (ease-out 함수 사용)
        life_ratio = self.lifetime / self.max_lifetime if self.max_lifetime > 0 else 0
        # ease-out 함수: 1 - (1-t)^2
        eased_ratio = 1 - (1 - life_ratio) ** 2
        self.alpha = max(0, eased_ratio)
        
    def is_alive(self):
        """파티클이 아직 살아있는지 확인"""
        return self.lifetime > 0
    
    def get_color_with_alpha(self):
        """투명도를 고려한 색상 반환"""
        return (*self.color, self.alpha)

