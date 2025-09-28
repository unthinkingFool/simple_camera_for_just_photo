import cv2

i=0

cap=cv2.VideoCapture(0)

while True:
    ret, frame=cap.read()

    if not ret:
        print(" cant open")
        break
    
    cv2.imshow("camera ", frame)
    
    if cv2.waitKey(1) & 0xFF == ord('c'):
        cv2.imwrite(f"hello{i}.png",frame)
        print(" photo captured successfully")
        i=i+1
    
    if cv2.waitKey(1) & 0xFF == ord('q'):
        print("closing camera...")
        break


cap.release()
cv2.destroyAllWindows()

