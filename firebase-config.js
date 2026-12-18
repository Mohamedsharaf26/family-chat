// إعدادات Firebase — انسخها من:
// Firebase Console → ⚙️ Project settings → General → Your apps → Web app → SDK setup and configuration → Config
// (القيم دي مش سرية، الحماية الحقيقية في firestore.rules و storage.rules)
self.FIREBASE_CONFIG = {
  apiKey: "AIzaSyAI9tjqi0z3aXREEQFaf96-MrcUgskc7Cw",
  authDomain: "family-chat-cfdc7.firebaseapp.com",
  projectId: "family-chat-cfdc7",
  storageBucket: "family-chat-cfdc7.firebasestorage.app",
  messagingSenderId: "105689942845",
  appId: "1:105689942845:web:5a5a07214af9f03f66d354"
};

// مفتاح الإشعارات — من: Project settings → Cloud Messaging → Web Push certificates → Generate key pair
self.VAPID_KEY = "REPLACE_ME";
