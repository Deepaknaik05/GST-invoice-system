# Bug Fix Plan for GST Invoice App

## Issues Identified:

### 1. **Typo in Folder Name**
- Folder is named "tampletes" (should be "templates")

### 2. **Typo in Route/Template**
- Route `/receiver_form` but template named `reciever.html` (should be consistent)

### 3. **Missing GST Calculation**
- Invoice displays GST % but doesn't calculate actual GST amount or total

### 4. **Download Function Bug**
- Downloads entire page HTML, not just the invoice content
- Doesn't capture the rendered template data properly

### 5. **No Input Validation**
- Form data accessed without validation

### 6. **No Error Handling**
- No try-except or error handling for form submission

### 7. **Missing CSRF Protection**
- Forms lack CSRF tokens (security issue)

### 8. **Print Styles Missing**
- No print-specific CSS for better printing

## Fixes to Implement:

### Step 1: Rename folder "tampletes" to "templates"
- Rename the folder to fix the typo

### Step 2: Fix app.py
- Add input validation
- Add error handling
- Add GST calculation (CGST, SGST, total)
- Update route to use consistent naming

### Step 3: Fix reciever.html
- Rename to receiver.html for consistency
- Add CSRF protection (Flask-WTF)

### Step 4: Fix invoice.html
- Add GST calculations display
- Fix download function to properly capture invoice
- Add print styles

### Step 5: Update requirements.txt
- Add Flask-WTF for CSRF protection

### Step 6: Create forms.py
- Create WTForms for validation

