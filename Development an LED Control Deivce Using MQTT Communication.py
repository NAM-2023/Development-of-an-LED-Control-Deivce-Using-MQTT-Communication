import paho.mqtt.client as mqtt   # MQTT 통신 기능을 위한 라이브러리 불러오기
import time                       # 시간 지연 기능 사용을 위한 라이브러리
from gpiozero import LED          # GPIO 핀으로 LED를 제어하기 위한 클래스 불러오기
import threading                  # 멀티스레드 기능 사용을 위한 라이브러리

greenLed = LED(16)                # GPIO 16번 핀에 연결된 초록 LED 설정
blueLed = LED(20)                 # GPIO 20번 핀에 연결된 파랑 LED 설정
redLed = LED(21)                  # GPIO 21번 핀에 연결된 빨강 LED 설정


def on_message(client, userdata, msg):          # MQTT 메시지를 수신했을 때 자동으로 실행되는 함수

    print(msg.topic + " " + str(msg.payload))   # 수신한 토픽과 메시지 출력

    message = msg.payload.decode()              # 바이트 형태 메시지를 문자열로 변환
    print(message)                              # 변환된 메시지 출력

    
    if message == "green_on":                   # 메시지 내용에 따라 LED 제어
        greenLed.on()                           # 초록 LED 켜기

    elif message == "green_off":
        greenLed.off()                          # 초록 LED 끄기

    elif message == "blue_on":
        blueLed.on()                            # 파랑 LED 켜기

    elif message == "blue_off":
        blueLed.off()                           # 파랑 LED 끄기

    elif message == "red_on":
        redLed.on()                             # 빨강 LED 켜기

    elif message == "red_off":
        redLed.off()                            # 빨강 LED 끄기


client = mqtt.Client()              # MQTT 클라이언트 객체 생성

client.on_message = on_message      # 메시지 수신 시 on_message 함수 실행하도록 설정

broker_address = "10.7.60.214"      # MQTT 브로커 IP 주소 설정

client.connect(broker_address)      # 브로커에 연결

client.subscribe("led", 1)          # "led" 토픽 구독, QoS 1 설정

count = 0                           # 발행할 숫자 초기값 설정


def send_thread():                  # 메시지를 주기적으로 발행하는 스레드 함수

    global count                    # 전역 변수 count 사용 선언

    while 1:                        # 무한 반복

        count = count + 1           # count 값 1 증가

        client.publish("hello", str(count))  # "hello" 토픽으로 count 값을 문자열 형태로 발행
        

        time.sleep(1.0)             # 1초 대기



task = threading.Thread(target=send_thread)  # send_thread 함수를 별도의 스레드로 생성

task.start()                        # 스레드 실행

client.loop_forever()               # 브로커로부터 메시지를 계속 수신 대기