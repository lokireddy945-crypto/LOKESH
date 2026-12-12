# Feature status matrix
| Feature | Included | Status |
|---|---|---|
| Responsive frontend, routes and landing page | Yes | Starter UI |
| About, technology, services, patients, doctors, contact, privacy, terms, products | Yes | Content shells |
| Supabase email/password registration and login | Yes | Requires project/email config |
| Email verification | Supabase signup flow | Requires provider templates |
| Password recovery request | Yes | Reset completion UI/provider flow needs finish |
| Google OAuth / MFA | Integration path | Not implemented |
| Patient, doctor, admin portals | Routes and shared dashboards | Full role-specific workflows pending |
| Doctor credential approval | DB schema | Admin workflow pending |
| Camera capture | Browser getUserMedia component | Device permission needed |
| File selection | Image/DICOM/NIfTI selection | Secure storage upload pending |
| Body selector | Selectable body regions | Illustrative only |
| DEEPDERM, hair, body, ALZMIND | API and adapter boundaries | No trained model |
| SENTIS | Module registry | Queue/worker pending |
| AI Assistant | UI/API boundary | Provider not configured |
| Assessment records | API/schema | Requires DB/JWT setup |
| Medical history | UI/API | Requires DB |
| Appointments | UI/API request contract | Persistence and availability checks pending |
| Reports/PDF | API/schema | PDF generation pending |
| Products | DB schema/page route | Catalogue/commerce pending |
| Notifications, consent, audit | DB schema | Services pending |
| Docker, CI and docs | Yes | Must test in deployment environment |
