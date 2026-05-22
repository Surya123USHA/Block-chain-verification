# Changelog

All notable changes to the Certificate Verification System.

## [2.0.0] - Firebase Migration - 2024

### 🔥 Major Changes

#### Migrated from MySQL to Firebase Firestore
- Replaced MySQL database with Firebase Firestore cloud database
- Removed all SQL dependencies and configuration
- Implemented Firebase Admin SDK for server-side operations

### ✨ Added

#### New Files
- `backend/firebase_config.py` - Firebase initialization and configuration
- `setup_firebase.py` - Firebase setup script with default users
- `FIREBASE_SETUP_GUIDE.md` - Comprehensive Firebase setup instructions
- `FIREBASE_STRUCTURE.md` - Detailed Firestore database structure documentation
- `MIGRATION_GUIDE.md` - Guide for migrating existing MySQL data to Firebase
- `QUICK_START.md` - Quick start guide for new users
- `CHANGELOG.md` - This file
- `.gitignore` - Git ignore file to protect sensitive credentials
- `backend/firebase-credentials.json.example` - Template for Firebase credentials
- `backend/uploads/.gitkeep` - Preserve uploads directory structure
- `backend/static/qrcodes/.gitkeep` - Preserve QR codes directory structure

#### Features
- Cloud-based database with automatic scaling
- No local database server required
- Real-time data synchronization capabilities
- Built-in security rules support
- Automatic backups (on paid plans)

### 🔄 Changed

#### Updated Files
- `requirements.txt` - Replaced `mysql-connector-python` with `firebase-admin`
- `backend/app.py` - Complete rewrite to use Firebase Firestore instead of MySQL
- `backend/config.py` - Removed MySQL configuration
- `README.md` - Updated with Firebase setup instructions

#### Database Operations
- User authentication now queries Firestore collections
- Certificate storage uses Firestore documents
- Merkle root storage in Firestore
- All CRUD operations converted to Firestore API

### 🗑️ Removed

#### Deleted Files
- `database.sql` - MySQL database schema (no longer needed)
- `setup_database.py` - MySQL setup script (replaced by `setup_firebase.py`)
- `setup_database_manual.py` - Manual MySQL setup (no longer needed)
- `verify_and_fix_db.py` - MySQL verification script (no longer needed)

#### Removed Dependencies
- `mysql-connector-python` - No longer required

### 🔧 Technical Details

#### Database Schema Changes
- **users**: MySQL table → Firestore collection
  - Auto-increment ID → Auto-generated document ID
  - All fields preserved with same names
  
- **certificates**: MySQL table → Firestore collection
  - Auto-increment ID → Auto-generated document ID
  - All fields preserved with same names
  
- **merkle_roots**: MySQL table → Firestore collection
  - Auto-increment ID → Auto-generated document ID
  - All fields preserved with same names

#### Query Changes
- SQL queries → Firestore queries
- `SELECT * FROM users WHERE username = ? AND password = ?` → `users_ref.where('username', '==', username).where('password', '==', password)`
- `INSERT INTO certificates` → `certs_ref.add(cert_data)`
- `DELETE FROM certificates WHERE id = ?` → `cert_ref.delete()`
- `ORDER BY issue_date DESC` → `order_by('issue_date', direction='DESCENDING')`

### 📊 Benefits of Firebase Migration

1. **No Database Server**: No need to install or maintain MySQL server
2. **Cloud-Based**: Access from anywhere with internet connection
3. **Scalability**: Automatic scaling with usage
4. **Real-time**: Built-in real-time synchronization support
5. **Security**: Built-in security rules and authentication
6. **Backups**: Automatic backups available
7. **Free Tier**: Generous free tier for development and small projects
8. **Global CDN**: Fast access from anywhere in the world

### ⚠️ Breaking Changes

1. **Database Setup**: Must create Firebase project and download credentials
2. **Configuration**: New `firebase-credentials.json` file required
3. **Setup Script**: Use `setup_firebase.py` instead of `setup_database.py`
4. **Document IDs**: Auto-generated strings instead of sequential integers
5. **Queries**: Some complex SQL queries may need restructuring for Firestore

### 🔐 Security Notes

1. **Credentials**: `firebase-credentials.json` must be kept secure
2. **Gitignore**: Added to prevent committing sensitive files
3. **Security Rules**: Should be configured in Firebase Console for production
4. **Password Storage**: Still using plain text (should implement hashing for production)

### 📝 Migration Path

For existing MySQL users:
1. Follow `MIGRATION_GUIDE.md` to migrate existing data
2. Keep MySQL backup until Firebase is verified working
3. Test thoroughly before removing MySQL

### 🚀 Getting Started

New users should:
1. Follow `QUICK_START.md` for fastest setup
2. Or see `FIREBASE_SETUP_GUIDE.md` for detailed instructions
3. Review `FIREBASE_STRUCTURE.md` to understand the database

### 📚 Documentation

All documentation has been updated to reflect Firebase:
- Setup guides
- Database structure
- API references
- Troubleshooting

### 🔮 Future Enhancements

Potential improvements for future versions:
- [ ] Implement Firebase Authentication for better user management
- [ ] Add password hashing (bcrypt/argon2)
- [ ] Implement Firebase Storage for QR code images
- [ ] Add Firebase Cloud Functions for serverless operations
- [ ] Implement real-time certificate updates
- [ ] Add Firebase Analytics
- [ ] Multi-language support
- [ ] Email notifications using Firebase
- [ ] Mobile app using Firebase SDK

---

## [1.0.0] - Initial Release

### Features
- Certificate issuance with SHA-256 hashing
- Merkle tree verification
- QR code generation and scanning
- Blockchain integration (optional)
- Admin and verifier dashboards
- MySQL database storage
- Web3 integration for Ethereum

---

**Note**: Version 2.0.0 represents a major architectural change from MySQL to Firebase. While the core functionality remains the same, the underlying database technology has been completely replaced.
