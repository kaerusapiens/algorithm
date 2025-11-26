#!/usr/bin/env python3
"""
전세계 인구 및 성비 통계 조회 스크립트
"""

from datetime import datetime

def get_world_population_stats():
    """
    전세계 인구 통계를 가져옵니다.
    """
    print("=" * 60)
    print("전세계 인구 및 성비 통계")
    print("=" * 60)
    print()
    
    # 웹 스크래핑 시도 (Worldometer)
    try:
        import urllib.request
        import re
        
        url = "https://www.worldometers.info/world-population/"
        headers = {
            'User-Agent': 'Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36'
        }
        
        req = urllib.request.Request(url, headers=headers)
        response = urllib.request.urlopen(req, timeout=10)
        html = response.read().decode('utf-8')
        
        # 인구 수 추출 (정규식 사용)
        population_match = re.search(r'<div class="maincounter-number"[^>]*>([^<]+)</div>', html)
        if population_match:
            population = population_match.group(1).strip()
            print(f"🌍 현재 세계 인구: {population}")
            print()
        else:
            raise Exception("인구 데이터를 찾을 수 없습니다")
        
        # 성비 정보 추출 시도
        male_match = re.search(r'<div[^>]*>([0-9,]+)</div>[^<]*<span[^>]*>Males</span>', html, re.IGNORECASE)
        female_match = re.search(r'<div[^>]*>([0-9,]+)</div>[^<]*<span[^>]*>Females</span>', html, re.IGNORECASE)
        
        if male_match and female_match:
            males = male_match.group(1).replace(',', '')
            females = female_match.group(1).replace(',', '')
            print(f"👨 남성 인구: {male_match.group(1)}")
            print(f"👩 여성 인구: {female_match.group(1)}")
            ratio = float(males) / float(females) * 100
            print(f"📊 성비 (남:여): 약 {ratio:.2f}:100")
            print()
        else:
            raise Exception("성비 데이터를 찾을 수 없습니다")
        
        return  # 성공적으로 데이터를 가져왔으면 종료
        
    except Exception as e:
        # 실시간 데이터 조회 실패 시 수동 통계 출력
        pass
    
    # 실시간 데이터를 가져오지 못한 경우 수동 통계 출력
    print_manual_stats()

def print_manual_stats():
    """
    수동으로 알려진 통계 정보를 출력합니다.
    """
    print("=" * 60)
    print("📊 일반적인 통계 정보 (2024년 기준 근사치)")
    print("=" * 60)
    print()
    print("🌍 전세계 인구:")
    print("   약 81억 명 (2024년 기준)")
    print()
    print("👥 성비 (남자:여자):")
    print("   약 101.7:100 (남자가 약간 더 많음)")
    print()
    print("📊 지역별 주요 통계:")
    print("   - 아시아: 약 47억 명 (전체의 약 59%)")
    print("   - 아프리카: 약 14억 명 (전체의 약 18%)")
    print("   - 유럽: 약 7.5억 명 (전체의 약 9%)")
    print("   - 북미: 약 6억 명 (전체의 약 7%)")
    print("   - 남미: 약 4.3억 명 (전체의 약 5%)")
    print("   - 오세아니아: 약 4,500만 명 (전체의 약 0.6%)")
    print()
    print("💡 참고사항:")
    print("   - 정확한 최신 데이터는 다음에서 확인하세요:")
    print("     * UN World Population Prospects")
    print("     * World Bank Open Data")
    print("     * CIA World Factbook")
    print("     * Worldometer (worldometers.info)")
    print()

if __name__ == "__main__":
    get_world_population_stats()
