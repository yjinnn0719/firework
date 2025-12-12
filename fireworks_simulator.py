"""
불꽃놀이 시뮬레이션 엔진 모듈
다양한 패턴의 불꽃놀이 효과를 생성하고 관리합니다.
"""

import numpy as np
import random
from particle import Particle


class FireworksSimulator:
    """불꽃놀이 시뮬레이션을 관리하는 클래스"""
    
    def __init__(self, width=800, height=600):
        """
        시뮬레이터 초기화
        
        Parameters:
        -----------
        width, height : int
            캔버스 크기
        """
        self.width = width
        self.height = height
        self.particles = []
        self.fireworks = []  # 발사 대기 중인 불꽃놀이
        
    def create_circular_explosion(self, x, y, color, num_particles=50, 
                                   speed=5.0, lifetime=60, gravity=0.1):
        """
        원형 폭발 패턴 생성 (더 자연스러운 폭발)
        
        Parameters:
        -----------
        x, y : float
            폭발 중심 위치
        color : tuple
            RGB 색상
        num_particles : int
            파티클 개수
        speed : float
            초기 속도 크기
        lifetime : float
            파티클 수명
        gravity : float
            중력 가속도
        """
        for _ in range(num_particles):
            # 더 자연스러운 각도 분포
            angle = random.uniform(0, 2 * np.pi)
            # 속도에 약간의 변동 추가 (더 자연스러운 폭발)
            speed_variation = speed * random.uniform(0.7, 1.3)
            
            vx = speed_variation * np.cos(angle) + random.uniform(-0.8, 0.8)
            vy = speed_variation * np.sin(angle) + random.uniform(-0.8, 0.8)
            
            particle = Particle(x, y, vx, vy, color, lifetime, gravity)
            self.particles.append(particle)
    
    def create_spiral_explosion(self, x, y, colors, num_particles=80,
                                speed=6.0, lifetime=70, gravity=0.1):
        """
        나선형 폭발 패턴 생성 (더 자연스러운 나선)
        
        Parameters:
        -----------
        x, y : float
            폭발 중심 위치
        colors : list
            색상 리스트
        num_particles : int
            파티클 개수
        speed : float
            초기 속도 크기
        lifetime : float
            파티클 수명
        gravity : float
            중력 가속도
        """
        for i in range(num_particles):
            # 더 부드러운 나선형 각도
            angle = (i / num_particles) * 4 * np.pi
            # 더 자연스러운 반경 팩터 (점진적 증가)
            radius_factor = (i / num_particles) * 0.6 + 0.4
            # 속도 변동 추가
            speed_variation = speed * random.uniform(0.8, 1.2)
            
            vx = speed_variation * radius_factor * np.cos(angle) + random.uniform(-0.5, 0.5)
            vy = speed_variation * radius_factor * np.sin(angle) + random.uniform(-0.5, 0.5)
            
            color = random.choice(colors)
            particle = Particle(x, y, vx, vy, color, lifetime, gravity)
            self.particles.append(particle)
    
    def create_multi_stage_explosion(self, x, y, colors, num_stages=3,
                                     particles_per_stage=40, speed=5.0,
                                     lifetime=60, gravity=0.1):
        """
        다단계 폭발 패턴 생성 (더 자연스러운 다단계 폭발)
        
        Parameters:
        -----------
        x, y : float
            폭발 중심 위치
        colors : list
            색상 리스트
        num_stages : int
            폭발 단계 수
        particles_per_stage : int
            각 단계당 파티클 수
        speed : float
            초기 속도 크기
        lifetime : float
            파티클 수명
        gravity : float
            중력 가속도
        """
        for stage in range(num_stages):
            # 각 단계의 속도와 수명을 더 자연스럽게 조절
            stage_speed = speed * (1.0 - stage * 0.15)  # 더 부드러운 속도 감소
            stage_lifetime = lifetime - stage * 8  # 더 부드러운 수명 감소
            
            for _ in range(particles_per_stage):
                angle = random.uniform(0, 2 * np.pi)
                # 속도 변동 추가
                speed_variation = stage_speed * random.uniform(0.75, 1.25)
                
                vx = speed_variation * np.cos(angle) + random.uniform(-0.7, 0.7)
                vy = speed_variation * np.sin(angle) + random.uniform(-0.7, 0.7)
                
                color = random.choice(colors)
                particle = Particle(x, y, vx, vy, color, stage_lifetime, gravity)
                self.particles.append(particle)
    
    def create_willow_explosion(self, x, y, color, num_particles=60,
                                speed=4.0, lifetime=80, gravity=0.15):
        """
        버드나무형 폭발 패턴 생성 (더 자연스러운 아래로 떨어지는 효과)
        
        Parameters:
        -----------
        x, y : float
            폭발 중심 위치
        color : tuple
            RGB 색상
        num_particles : int
            파티클 개수
        speed : float
            초기 속도 크기
        lifetime : float
            파티클 수명
        gravity : float
            중력 가속도
        """
        for _ in range(num_particles):
            # 더 자연스러운 각도 분포 (아래쪽으로 넓게 퍼짐)
            angle = random.uniform(-np.pi/2.5, np.pi/2.5)  # 아래쪽으로
            # 속도 변동 추가
            speed_variation = speed * random.uniform(0.7, 1.3)
            
            vx = speed_variation * np.cos(angle) + random.uniform(-1.2, 1.2)
            vy = speed_variation * np.sin(angle) + random.uniform(-0.7, 0.7)
            
            particle = Particle(x, y, vx, vy, color, lifetime, gravity)
            self.particles.append(particle)
    
    def launch_firework(self, pattern_type, x, y, colors, **kwargs):
        """
        불꽃놀이 발사
        
        Parameters:
        -----------
        pattern_type : str
            패턴 타입 ('circular', 'spiral', 'multi_stage', 'willow')
        x, y : float
            발사 위치
        colors : list or tuple
            색상 리스트 또는 단일 색상
        **kwargs : dict
            추가 파라미터
        """
        if isinstance(colors, tuple):
            colors = [colors]
        
        # multi_stage 패턴의 경우 num_particles를 particles_per_stage로 변환
        if pattern_type == 'multi_stage':
            kwargs_copy = kwargs.copy()
            if 'num_particles' in kwargs_copy:
                kwargs_copy['particles_per_stage'] = kwargs_copy.pop('num_particles')
            kwargs = kwargs_copy
        
        if pattern_type == 'circular':
            self.create_circular_explosion(x, y, colors[0], **kwargs)
        elif pattern_type == 'spiral':
            self.create_spiral_explosion(x, y, colors, **kwargs)
        elif pattern_type == 'multi_stage':
            self.create_multi_stage_explosion(x, y, colors, **kwargs)
        elif pattern_type == 'willow':
            self.create_willow_explosion(x, y, colors[0], **kwargs)
    
    def update(self):
        """모든 파티클 업데이트 및 사망한 파티클 제거"""
        for particle in self.particles:
            particle.update()
        
        # 사망한 파티클 제거
        self.particles = [p for p in self.particles if p.is_alive()]
    
    def get_particles(self):
        """현재 활성 파티클 리스트 반환"""
        return self.particles
    
    def clear(self):
        """모든 파티클 제거"""
        self.particles = []
        self.fireworks = []

