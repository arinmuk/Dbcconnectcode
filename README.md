# Dbconnections – MongoDB list collections

Connect to MongoDB and print a list of collections (Node.js or Python).

---

## Python

### Setup

```bash
pip install -r requirements.txt
```

### Usage

**Default (localhost, default DB):**
```bash
python list_collections.py
```

**Custom URI and database (PowerShell):**
```powershell
$env:MONGODB_URI="mongodb://localhost:27017/yourdb"; python list_collections.py
$env:DB_NAME="mydb"; python list_collections.py
```

**With auth:**
```powershell
$env:MONGODB_URI="mongodb://user:pass@host:27017/yourdb"; python list_collections.py
```

**Atlas:**
```powershell
$env:MONGODB_URI="mongodb+srv://user:pass@cluster.mongodb.net/yourdb"; python list_collections.py
```

- `MONGODB_URI` – connection string (default: `mongodb://localhost:27017`)
- `DB_NAME` – database name (optional; if unset, uses DB from URI or `test`)

---

## Node.js

### Setup

```bash
npm install
```

### Usage

**Default:** `node list-collections.js`

**Custom URI (PowerShell):**
```powershell
$env:MONGODB_URI="mongodb://localhost:27017/yourdb"; node list-collections.js
$env:MONGODB_URI="mongodb+srv://user:pass@cluster.mongodb.net/yourdb"; node list-collections.js
```
