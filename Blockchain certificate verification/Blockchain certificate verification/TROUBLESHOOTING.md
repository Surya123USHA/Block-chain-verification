# Troubleshooting Guide

Common issues and solutions for the Certificate Verification System.

---

## ✅ Application is Running!

**Good news!** If you see this message:
```
✅ Firebase initialized successfully!
 * Running on http://127.0.0.1:5000
```

Your application is working! Open http://localhost:5000 in your browser.

---

## 🔥 Firebase Issues

### Error: "firebase-credentials.json not found"

**Solution:**
1. Download your Firebase service account key from Firebase Console
2. Save it as `backend/firebase-credentials.json`
3. See [FIREBASE_SETUP_GUIDE.md](FIREBASE_SETUP_GUIDE.md) for detailed steps

---

## 📦 Dependency Issues

### Error: "numpy.core.multiarray failed to import" or NumPy version conflict

**Symptoms:**
- Error about NumPy 1.x vs 2.x compatibility
- "_ARRAY_API not found" error
- opencv-python import fails

**Solution:**

This happens when opencv-python is incompatible with NumPy 2.x (required by Python 3.13+).

**Fix: Upgrade opencv-python**
```bash
pip install --upgrade opencv-python
```

This will install opencv-python 4.13+ which is compatible with NumPy 2.x.

---

### Error: "No module named 'firebase_admin'"

**Solution:**
```bash
pip install -r requirements.txt
```

---

### Error: "No module named 'cv2'" or "No module named 'pyzbar'"

**Solution:**

**For opencv-python:**
```bash
pip install --upgrade opencv-python
```

**For pyzbar:**

On Windows:
```bash
pip install pyzbar
```

On Mac:
```bash
brew install zbar
pip install pyzbar
```

On Linux:
```bash
sudo apt-get install libzbar0
pip install pyzbar
```

---

## 🌐 Application Issues

### Error: "Address already in use" or "Port 5000 is already in use"

**Solution:**

**Windows:**
```bash
netstat -ano | findstr :5000
taskkill /PID <PID> /F
```

**Mac/Linux:**
```bash
lsof -ti:5000 | xargs kill -9
```

---

## 🔐 Login Issues

### Error: "Invalid credentials"

**Solution:**

Run the setup script to create default users:
```bash
python setup_firebase.py
```

Default credentials:
- Admin: `admin` / `admin123`
- Verifier: `verifier` / `verify123`

---

## 🆘 Still Having Issues?

1. Run `python check_setup.py` to diagnose
2. Check [FIREBASE_SETUP_GUIDE.md](FIREBASE_SETUP_GUIDE.md)
3. Review error messages carefully
4. Check Firebase Console for errors

---

**Most issues are resolved by upgrading opencv-python and ensuring Firebase credentials are in place!** 🎯
