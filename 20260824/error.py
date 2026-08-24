#문제 : 상위 IP, 상태 코드 분포, 가장 빈번하게 발생한 에러 메시지 Top K를 효율적으로 추출하도록

import os
import sys

def parse_log_file(file_path, top_k=5):
    # 파일 존재??
    if not os.path.exists(file_path):
        print("파일이 존재하지 않습니다!")
        return

    ip_counts = {}
    status_counts = {}
    error_list = []

    # 파일 읽어오기
    f = open(file_path, 'r', encoding='utf-8')
    lines = f.readlines()
    f.close()

    for line in lines:
        line = line.strip()
        if len(line) == 0:
            continue
        
        try:
            parts = line.split(' ')
            ip = parts[0]
            
            status = parts[4].replace('"', '') 
            
            msg = line.split('"')[-2]

            # IP 카운트
            if ip in ip_counts:
                ip_counts[ip] += 1
            else:
                ip_counts[ip] = 1

            # 상태 코드 카운트
            if status in status_counts:
                status_counts[status] += 1
            else:
                status_counts[status] = 1

            # 에러 메시지
            if status.startswith('4') or status.startswith('5'):
                error_list.append(msg)

        except Exception as e:
            continue

    # 정렬
    sorted_ips = sorted(ip_counts.items(), key=lambda x: x[1], reverse=True)
    
    # 에러 메시지 횟수
    error_counts = {}
    for err in error_list:
        if err in error_counts:
            error_counts[err] += 1
        else:
            error_counts[err] = 1
            
    sorted_errors = sorted(error_counts.items(), key=lambda x: x[1], reverse=True)

    print("===== 분석 결과 =====")
    print(f"1. 가장 많이 요청한 IP Top {top_k}")
    # 인덱스 슬라이싱으로 top_k 만큼 잘라서 출력
    for ip, count in sorted_ips[:top_k]:
        print(f"IP: {ip} -> {count}번")

    print("\n2. 상태 코드 응답 수")
    for status, count in status_counts.items():
        print(f"Code {status}: {count}개")

    print(f"\n3. 많이 발생한 에러 Top {top_k}")
    for err, count in sorted_errors[:top_k]:
        print(f"에러: {err} -> {count}회")


if __name__ == "__main__":
    if len(sys.argv) > 1:
        log_file = sys.argv[1]
    else:
        log_file = "sample.log"

    parse_log_file(log_file)