# SWY Project 스토어 앱 (Capacitor)
웹 화면 ../app (data.json·img·logo.png만 교체 → `npm run sync`).
## 빌드
```
npm run setup          # 최초 1회 (ios는 Mac)
npx cap sync           # 화면 수정 후마다
npm run android        # Android Studio에서 서명 빌드(AAB)
npm run ios            # Xcode에서 Archive
```
- appId: kr.swyproject.app (capacitor.config.json에서 변경)
- 푸시: Android는 Firebase google-services.json을 android/app/에, iOS는 Push Notifications capability + APNs 키 필요. 토큰은 '소식' 탭 버튼으로 요청.
- 아이콘: ../app/make_icons.py로 192/512 생성, 스토어용 1024는 logo.png 확대본 사용
## 앱 기능(심사 4.2 대비): 찜(♥, 기기 저장), 공유, 오프라인 보기, 신상품 알림 요청
