import cv2

img = cv2.imread("wifi.png")

detector = cv2.wechat_qrcode_WeChatQRCode()

result, points = detector.detectAndDecode(img)

print("Decoded:", result)