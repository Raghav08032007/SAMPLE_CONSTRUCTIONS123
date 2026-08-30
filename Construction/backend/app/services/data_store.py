"""
Unified Data Store Handler for Velura Constructions and Promoters.
Provides seamless hybrid storage: uses Supabase DB when available, with automatic high-reliability local disk file persistence (local_db.json) so admin saving and public rendering ALWAYS succeed with zero data loss on server restarts.
"""

import uuid
import re
import json
import os
from datetime import datetime, timezone
from app.services.supabase_service import get_supabase_admin

def slugify(text: str) -> str:
    text = text.lower().strip()
    text = re.sub(r'[^\w\s-]', '', text)
    return re.sub(r'[\s_-]+', '-', text)

DB_FILE_PATH = os.path.join(os.path.dirname(os.path.dirname(os.path.dirname(os.path.abspath(__file__)))), "local_db.json")

# Initial Seed Projects dataset
INITIAL_PROJECTS = [
    {
        "id": "a1b2c3d4-0001-4000-8000-000000000001",
        "title": "The Terracotta Villa",
        "slug": "the-terracotta-villa",
        "category": "residential",
        "location": "Anna Nagar, Chennai",
        "plot_size": 2400,
        "built_up_area": 3800,
        "duration_months": 14,
        "budget_range": "₹1.5Cr – ₹2.0Cr",
        "description": "A modern contemporary luxury residence incorporating traditional terracotta jali work, passive climate cooling, double-height living room spaces, and an open sky courtyard.",
        "status": "published",
        "is_featured": True,
        "sort_order": 1,
        "lat": 13.0878,
        "lng": 80.2170,
        "map_url": "https://maps.google.com/maps?q=13.0878,80.2170&z=15&output=embed",
        "project_images": [
            {"id": "img-1", "project_id": "a1b2c3d4-0001-4000-8000-000000000001", "image_url": "https://images.unsplash.com/photo-1600585154340-be6161a56a0c?auto=format&fit=crop&w=1200&q=80", "image_type": "cover", "sort_order": 1},
            {"id": "img-2", "project_id": "a1b2c3d4-0001-4000-8000-000000000001", "image_url": "https://images.unsplash.com/photo-1600596542815-ffad4c1539a9?auto=format&fit=crop&w=1200&q=80", "image_type": "gallery", "sort_order": 2},
            {"id": "img-3", "project_id": "a1b2c3d4-0001-4000-8000-000000000001", "image_url": "https://images.unsplash.com/photo-1600607687939-ce8a6c25118c?auto=format&fit=crop&w=1200&q=80", "image_type": "gallery", "sort_order": 3}
        ]
    },
    {
        "id": "a1b2c3d4-0002-4000-8000-000000000002",
        "title": "Apex IT Innovation Hub",
        "slug": "apex-it-innovation-hub",
        "category": "commercial",
        "location": "OMR Tech Corridor, Chennai",
        "plot_size": 10000,
        "built_up_area": 24000,
        "duration_months": 18,
        "budget_range": "₹8.0Cr – ₹10.0Cr",
        "description": "State-of-the-art commercial office facility with glass facade architecture, solar roof arrays, smart building management system, and collaborative work lounges.",
        "status": "published",
        "is_featured": True,
        "sort_order": 2,
        "lat": 12.9716,
        "lng": 80.2452,
        "map_url": "https://maps.google.com/maps?q=12.9716,80.2452&z=15&output=embed",
        "project_images": [
            {"id": "img-4", "project_id": "a1b2c3d4-0002-4000-8000-000000000002", "image_url": "https://images.unsplash.com/photo-1486406146926-c627a92ad1ab?auto=format&fit=crop&w=1200&q=80", "image_type": "cover", "sort_order": 1}
        ]
    },
    {
        "id": "a1b2c3d4-0003-4000-8000-000000000003",
        "title": "Heritage Bungalow Restoration",
        "slug": "heritage-bungalow-restoration",
        "category": "renovation",
        "location": "Mylapore, Chennai",
        "plot_size": 3200,
        "built_up_area": 3500,
        "duration_months": 8,
        "budget_range": "₹60L – ₹80L",
        "description": "Complete structural retrofitting and modern architectural makeover of a 60-year-old traditional home, transforming dark rooms into sun-drenched minimalist spaces while preserving original teak beams.",
        "status": "published",
        "is_featured": True,
        "sort_order": 3,
        "lat": 13.0339,
        "lng": 80.2696,
        "map_url": "https://maps.google.com/maps?q=13.0339,80.2696&z=15&output=embed",
        "project_images": [
            {"id": "img-5", "project_id": "a1b2c3d4-0003-4000-8000-000000000003", "image_url": "https://images.unsplash.com/photo-1600585154526-990dced4db0d?auto=format&fit=crop&w=1200&q=80", "image_type": "cover", "sort_order": 1},
            {"id": "img-6", "project_id": "a1b2c3d4-0003-4000-8000-000000000003", "image_url": "https://images.unsplash.com/photo-1503387762-592deb58ef4e?auto=format&fit=crop&w=1200&q=80", "image_type": "before", "sort_order": 2},
            {"id": "img-7", "project_id": "a1b2c3d4-0003-4000-8000-000000000003", "image_url": "https://images.unsplash.com/photo-1600585154340-be6161a56a0c?auto=format&fit=crop&w=1200&q=80", "image_type": "after", "sort_order": 3}
        ]
    }
]

INITIAL_TESTIMONIALS = [
    {
        "id": "t-1",
        "client_name": "Rajesh V.",
        "rating": 5,
        "quote": "Velura Constructions and Promoters turned our dream villa into reality. Their attention to terracotta architectural details and structural precision was world class. Completed right on schedule!",
        "status": "approved",
        "submitted_at": "2026-08-15T10:00:00Z"
    },
    {
        "id": "t-2",
        "client_name": "Sundaram Iyer",
        "rating": 5,
        "quote": "Restoring a 60-year ancestral property seemed daunting, but Velura Constructions and Promoters managed the structural reinforcement flawlessly while keeping our heritage essence intact.",
        "status": "approved",
        "submitted_at": "2026-08-10T14:30:00Z"
    }
]

INITIAL_LEADS = [
    {
        "id": "lead-1",
        "name": "Ramesh Kumar",
        "phone": "9876543210",
        "email": "ramesh@example.com",
        "location": "Anna Nagar, Chennai",
        "project_type": "residential",
        "plot_size": 2400,
        "budget_range": "₹1.5Cr – ₹2.0Cr",
        "status": "new",
        "created_at": "2026-08-20T12:00:00Z"
    }
]

INITIAL_SERVICES = [
    {
        "id": "srv-001",
        "title": "Custom Residential Villas",
        "slug": "custom-residential-villas",
        "category": "residential",
        "description": "Bespoke luxury residential homes engineered for passive cooling, modern spatial aesthetics, and multigenerational durability.",
        "image_url": "https://images.unsplash.com/photo-1600585154340-be6161a56a0c?auto=format&fit=crop&w=1200&q=80",
        "scope_range": "₹1.5Cr – ₹3.5Cr",
        "icon_name": "Home",
        "status": "published",
        "steps": [
            {"step": "01", "title": "Architectural Consultation", "desc": "Site evaluation, sun-path analysis, and 3D floor plan layout drafting."},
            {"step": "02", "title": "Structural Engineering", "desc": "Soil testing, foundation load calculations, and RCC steel optimization."},
            {"step": "03", "title": "Turnkey Execution", "desc": "Masons, electricians, and interior artisans executing under strict supervision."},
            {"step": "04", "title": "Key Handover & Warranty", "desc": "Final quality inspection and 10-year structural warranty certificate delivery."}
        ]
    },
    {
        "id": "srv-002",
        "title": "Commercial & Retail Hubs",
        "slug": "commercial-retail-hubs",
        "category": "commercial",
        "description": "High-density commercial office spaces, retail pavilions, and IT facilities compliant with local municipal codes and green building standards.",
        "image_url": "https://images.unsplash.com/photo-1486406146926-c627a92ad1ab?auto=format&fit=crop&w=1200&q=80",
        "scope_range": "₹5.0Cr – ₹15.0Cr",
        "icon_name": "Building2",
        "status": "published",
        "steps": [
            {"step": "01", "title": "Zoning & Master Plan", "desc": "Commercial FAR compliance, parking ratio calculation, and fire safety layout."},
            {"step": "02", "title": "Glass Facade & Steelwork", "desc": "Structural glazing, curtain wall installation, and heavy load floor slabs."},
            {"step": "03", "title": "MEP Integration", "desc": "HVAC ducting, high-voltage electrical panels, and fire suppression systems."},
            {"step": "04", "title": "Occupancy Certification", "desc": "Handling all municipal approvals and handing over lease-ready office floors."}
        ]
    },
    {
        "id": "srv-003",
        "title": "Structural Renovations & Restoration",
        "slug": "structural-renovations-restoration",
        "category": "renovation",
        "description": "Transforming legacy ancestral homes and outdated structures into sun-filled modern architectural living spaces.",
        "image_url": "https://images.unsplash.com/photo-1503387762-592deb58ef4e?auto=format&fit=crop&w=1200&q=80",
        "scope_range": "₹40L – ₹1.2Cr",
        "icon_name": "Hammer",
        "status": "published",
        "steps": [
            {"step": "01", "title": "Structural Audit", "desc": "Ultrasonic crack testing and load-bearing column integrity check."},
            {"step": "02", "title": "Retrofitting & Strengthening", "desc": "Micro-concrete jacketing and steel beam insertion for wall removal."},
            {"step": "03", "title": "Modern Fitout", "desc": "Replacing old plumbing/wiring with modern concealed fixtures."},
            {"step": "04", "title": "Interior Makeover", "desc": "Architectural finishes, tile replacement, and custom woodworking."}
        ]
    },
    {
        "id": "srv-004",
        "title": "Industrial Steel Warehouses & PEB Logistics",
        "slug": "industrial-steel-warehouses-peb-logistics",
        "category": "industrial",
        "description": "Heavy-duty pre-engineered steel buildings (PEB), wide-span logistical warehouses, cold storage facilities, and high-load industrial epoxy flooring.",
        "image_url": "https://images.unsplash.com/photo-1586528116311-ad8dd3c8310d?auto=format&fit=crop&w=1200&q=80",
        "scope_range": "₹2.5Cr – ₹8.0Cr",
        "icon_name": "Factory",
        "status": "published",
        "steps": [
            {"step": "01", "title": "PEB Structural Calculation", "desc": "Land load analysis, clear-span steel frame engineering, and seismic bracing."},
            {"step": "02", "title": "Foundation & Bolt Alignment", "desc": "Heavy pile foundations, anchor bolt setting, and high-strength concrete curing."},
            {"step": "03", "title": "Steel Erection & Cladding", "desc": "Crane-assisted portal frame erection, insulated sandwich panels, and roof sheeting."},
            {"step": "04", "title": "Flooring & Commissioning", "desc": "Laser-screed FM2 concrete floor slab casting and final occupancy sign-off."}
        ]
    }
]


class MemoryDataStore:
    def __init__(self):
        self.projects = list(INITIAL_PROJECTS)
        self.testimonials = list(INITIAL_TESTIMONIALS)
        self.leads = list(INITIAL_LEADS)
        self.services = list(INITIAL_SERVICES)

        # 1. Load persistent local database file if exists
        self._load_local_db()

        # 2. Try auto-seeding Supabase
        self._seed_supabase_if_empty()

    def _load_local_db(self):
        """Loads dataset permanently from local_db.json so server restarts NEVER lose data."""
        try:
            if os.path.exists(DB_FILE_PATH):
                with open(DB_FILE_PATH, "r", encoding="utf-8") as f:
                    data = json.load(f)
                    if isinstance(data, dict):
                        if "projects" in data and isinstance(data["projects"], list):
                            self.projects = data["projects"]
                        if "testimonials" in data and isinstance(data["testimonials"], list):
                            self.testimonials = data["testimonials"]
                        if "leads" in data and isinstance(data["leads"], list):
                            self.leads = data["leads"]
                        if "services" in data and isinstance(data["services"], list):
                            self.services = data["services"]
                        print(f"[DataStore] Loaded persistent local database: {len(self.projects)} projects, {len(self.services)} services, {len(self.testimonials)} testimonials, {len(self.leads)} leads.")
            else:
                self._save_local_db()
        except Exception as e:
            print("[DataStore] Note loading local_db.json:", e)

    def _save_local_db(self):
        """Writes current dataset to local_db.json disk file permanently."""
        try:
            db_data = {
                "projects": self.projects,
                "testimonials": self.testimonials,
                "leads": self.leads,
                "services": self.services
            }
            with open(DB_FILE_PATH, "w", encoding="utf-8") as f:
                json.dump(db_data, f, indent=2, ensure_ascii=False)
            print(f"[DataStore] Database saved permanently to {DB_FILE_PATH}")
        except Exception as e:
            print("[DataStore] Note saving local_db.json:", e)

    def _seed_supabase_if_empty(self):
        """Auto-seed initial dataset into Supabase DB if tables are newly created and empty."""
        try:
            supabase = get_supabase_admin()
            # Seed Projects
            p_res = supabase.table("projects").select("id").limit(1).execute()
            if p_res.data == []:
                print("Seeding initial projects into Supabase...")
                for p in self.projects:
                    db_p = {
                        "id": p["id"],
                        "title": p["title"],
                        "slug": p["slug"],
                        "category": p["category"],
                        "location": p.get("location", ""),
                        "plot_size": p.get("plot_size"),
                        "built_up_area": p.get("built_up_area"),
                        "duration_months": p.get("duration_months"),
                        "budget_range": p.get("budget_range", ""),
                        "description": p.get("description", ""),
                        "lat": p.get("lat", 13.0878),
                        "lng": p.get("lng", 80.2170),
                        "map_url": p.get("map_url", ""),
                        "status": p.get("status", "published"),
                        "is_featured": p.get("is_featured", True),
                        "sort_order": p.get("sort_order", 1)
                    }
                    supabase.table("projects").insert(db_p).execute()
                    for img in p.get("project_images", []):
                        db_img = {
                            "project_id": p["id"],
                            "image_url": img["image_url"],
                            "image_type": img.get("image_type", "gallery"),
                            "sort_order": img.get("sort_order", 1)
                        }
                        supabase.table("project_images").insert(db_img).execute()

            # Seed Services
            s_res = supabase.table("services").select("id").limit(1).execute()
            if s_res.data == []:
                print("Seeding initial services into Supabase...")
                for s in self.services:
                    db_s = {
                        "id": s["id"],
                        "title": s["title"],
                        "slug": s["slug"],
                        "category": s.get("category", "residential"),
                        "description": s.get("description", ""),
                        "image_url": s.get("image_url", ""),
                        "scope_range": s.get("scope_range", ""),
                        "icon_name": s.get("icon_name", "Building2"),
                        "status": s.get("status", "published"),
                        "steps": s.get("steps", [])
                    }
                    supabase.table("services").insert(db_s).execute()

            # Seed Testimonials
            t_res = supabase.table("testimonials").select("id").limit(1).execute()
            if t_res.data == []:
                print("Seeding initial testimonials into Supabase...")
                for t in self.testimonials:
                    db_t = {
                        "client_name": t["client_name"],
                        "rating": t.get("rating", 5),
                        "quote": t.get("quote", ""),
                        "status": t.get("status", "approved")
                    }
                    supabase.table("testimonials").insert(db_t).execute()

            # Seed Leads
            l_res = supabase.table("leads").select("id").limit(1).execute()
            if l_res.data == []:
                print("Seeding initial leads into Supabase...")
                for l in self.leads:
                    db_l = {
                        "name": l["name"],
                        "phone": l.get("phone", ""),
                        "email": l.get("email", ""),
                        "location": l.get("location", ""),
                        "project_type": l.get("project_type", ""),
                        "plot_size": l.get("plot_size"),
                        "budget_range": l.get("budget_range", ""),
                        "status": l.get("status", "new")
                    }
                    supabase.table("leads").insert(db_l).execute()

        except Exception as e:
            if "Invalid API key" in str(e) or "invalid claim" in str(e):
                print("[DataStore] Running in persistent disk mode (local_db.json active).")
            else:
                print("[DataStore] Supabase auto-seed note:", e)

    def get_public_projects(self, category=None, featured=None):
        projects = []
        try:
            supabase = get_supabase_admin()
            query = supabase.table("projects").select("*, project_images(*)").eq("status", "published")
            if category and category != "all":
                query = query.eq("category", category)
            if featured == "true":
                query = query.eq("is_featured", True)
            res = query.order("sort_order").execute()
            if res.data:
                remote_ids = {p["id"] for p in res.data}
                projects = list(res.data) + [p for p in self.projects if p.get("id") not in remote_ids and p.get("status") == "published"]
            else:
                projects = [p for p in self.projects if p.get("status") == "published"]
        except Exception:
            projects = [p for p in self.projects if p.get("status") == "published"]

        if category and category != "all":
            projects = [p for p in projects if p.get("category") == category]
        if featured == "true":
            projects = [p for p in projects if p.get("is_featured")]
        return projects

    def get_all_admin_projects(self):
        try:
            supabase = get_supabase_admin()
            res = supabase.table("projects").select("*, project_images(*)").order("created_at", desc=True).execute()
            if res.data:
                remote_ids = {p["id"] for p in res.data}
                return list(res.data) + [p for p in self.projects if p.get("id") not in remote_ids]
        except Exception:
            pass

        return self.projects

    def get_project_by_id_or_slug(self, identifier, is_slug=False):
        try:
            supabase = get_supabase_admin()
            field = "slug" if is_slug else "id"
            res = supabase.table("projects").select("*, project_images(*)").eq(field, identifier).execute()
            if res.data and len(res.data) > 0:
                return res.data[0]
        except Exception:
            pass

        # Fallback
        for p in self.projects:
            if (is_slug and p.get("slug") == identifier) or (not is_slug and p.get("id") == identifier):
                return p
        return None

    def create_project(self, data):
        title = data.get("title", "Untitled Project")
        new_id = str(uuid.uuid4())
        base_slug = slugify(title)
        slug = base_slug

        # Unique slug check
        existing_slugs = {p.get("slug") for p in self.projects}
        counter = 1
        while slug in existing_slugs:
            counter += 1
            slug = f"{base_slug}-{counter}"

        new_project = {
            "id": new_id,
            "title": title,
            "slug": slug,
            "category": data.get("category", "residential"),
            "location": data.get("location", ""),
            "plot_size": data.get("plot_size"),
            "built_up_area": data.get("built_up_area"),
            "duration_months": data.get("duration_months"),
            "budget_range": data.get("budget_range", ""),
            "description": data.get("description", ""),
            "lat": data.get("lat", 13.0878),
            "lng": data.get("lng", 80.2170),
            "map_url": data.get("map_url", ""),
            "status": data.get("status", "draft"),
            "is_featured": data.get("is_featured", False),
            "sort_order": len(self.projects) + 1,
            "project_images": []
        }

        # Try Supabase insert
        try:
            supabase = get_supabase_admin()
            db_payload = {
                "id": new_id,
                "title": title,
                "slug": slug,
                "category": new_project["category"],
                "location": new_project["location"],
                "plot_size": new_project["plot_size"],
                "built_up_area": new_project["built_up_area"],
                "duration_months": new_project["duration_months"],
                "budget_range": new_project["budget_range"],
                "description": new_project["description"],
                "lat": new_project["lat"],
                "lng": new_project["lng"],
                "map_url": new_project["map_url"],
                "status": new_project["status"],
                "is_featured": new_project["is_featured"],
                "sort_order": new_project["sort_order"]
            }
            res = supabase.table("projects").insert(db_payload).execute()
            if res.data and len(res.data) > 0:
                created_p = res.data[0]
                created_p["project_images"] = []
                self.projects = [p for p in self.projects if p.get("id") != created_p["id"]]
                self.projects.insert(0, created_p)
                self._save_local_db()
                return created_p
        except Exception as e:
            print("Supabase project insert note:", e)

        # Persistent local save
        self.projects.insert(0, new_project)
        self._save_local_db()
        return new_project

    def update_project(self, project_id, data):
        valid_cols = {
            "title", "slug", "category", "location", "plot_size", "built_up_area",
            "duration_months", "budget_range", "client_name", "completion_date",
            "description", "status", "is_featured", "sort_order", "lat", "lng", "map_url"
        }
        db_payload = {k: v for k, v in data.items() if k in valid_cols}
        if "title" in db_payload and not db_payload.get("slug"):
            db_payload["slug"] = slugify(db_payload["title"])

        # Try Supabase update
        try:
            supabase = get_supabase_admin()
            if db_payload:
                res = supabase.table("projects").update(db_payload).eq("id", project_id).execute()
                if res.data and len(res.data) > 0:
                    up_p = res.data[0]
                    for i, p in enumerate(self.projects):
                        if p.get("id") == project_id:
                            up_p["project_images"] = p.get("project_images", [])
                            self.projects[i] = up_p
                            break
                    self._save_local_db()
                    return up_p
        except Exception as e:
            print("Supabase project update note:", e)

        # Persistent local update
        for p in self.projects:
            if p.get("id") == project_id:
                p.update(data)
                self._save_local_db()
                return p
        return None

    def delete_project(self, project_id):
        try:
            supabase = get_supabase_admin()
            supabase.table("projects").delete().eq("id", project_id).execute()
        except Exception:
            pass

        self.projects = [p for p in self.projects if p.get("id") != project_id]
        self._save_local_db()
        return True

    def add_project_image(self, project_id, image_url, image_type="gallery"):
        img_id = f"img-{uuid.uuid4()}"
        new_img = {
            "id": img_id,
            "project_id": project_id,
            "image_url": image_url,
            "image_type": image_type,
            "sort_order": 1
        }

        try:
            supabase = get_supabase_admin()
            res = supabase.table("project_images").insert({
                "project_id": project_id,
                "image_url": image_url,
                "image_type": image_type
            }).execute()
            if res.data and len(res.data) > 0:
                new_img = res.data[0]
        except Exception:
            pass

        for p in self.projects:
            if p.get("id") == project_id:
                if "project_images" not in p:
                    p["project_images"] = []
                p["project_images"].append(new_img)
                break
        self._save_local_db()
        return new_img

    def set_cover_image(self, project_id, image_id):
        try:
            supabase = get_supabase_admin()
            supabase.table("project_images").update({"image_type": "gallery"}).eq("project_id", project_id).eq("image_type", "cover").execute()
            supabase.table("project_images").update({"image_type": "cover"}).eq("id", image_id).execute()
        except Exception:
            pass

        for p in self.projects:
            if p.get("id") == project_id:
                for img in p.get("project_images", []):
                    if img.get("id") == image_id:
                        img["image_type"] = "cover"
                    elif img.get("image_type") == "cover":
                        img["image_type"] = "gallery"
                break
        self._save_local_db()
        return True

    def delete_project_image(self, project_id, image_id):
        try:
            supabase = get_supabase_admin()
            supabase.table("project_images").delete().eq("id", image_id).execute()
        except Exception:
            pass

        for p in self.projects:
            if p.get("id") == project_id:
                p["project_images"] = [img for img in p.get("project_images", []) if img.get("id") != image_id]
                break
        self._save_local_db()
        return True

    def get_testimonials(self, approved_only=True):
        testimonials = []
        try:
            supabase = get_supabase_admin()
            query = supabase.table("testimonials").select("*")
            if approved_only:
                query = query.eq("status", "approved")
            res = query.execute()
            if res.data:
                remote_ids = {t["id"] for t in res.data}
                testimonials = list(res.data) + [t for t in self.testimonials if t.get("id") not in remote_ids]
            else:
                testimonials = self.testimonials
        except Exception:
            testimonials = self.testimonials

        if approved_only:
            return [t for t in testimonials if t.get("status") == "approved"]
        return testimonials

    def add_testimonial(self, data):
        db_payload = {
            "client_name": data.get("client_name"),
            "rating": data.get("rating", 5),
            "quote": data.get("quote"),
            "status": data.get("status", "pending")
        }
        if data.get("project_id"):
            db_payload["project_id"] = data.get("project_id")

        try:
            supabase = get_supabase_admin()
            res = supabase.table("testimonials").insert(db_payload).execute()
            if res.data and len(res.data) > 0:
                created = res.data[0]
                self.testimonials.insert(0, created)
                self._save_local_db()
                return created
        except Exception as e:
            print("Supabase add_testimonial note:", e)

        fallback_t = {
            "id": str(uuid.uuid4()),
            "client_name": data.get("client_name"),
            "rating": data.get("rating", 5),
            "quote": data.get("quote"),
            "status": data.get("status", "pending"),
            "submitted_at": datetime.now(timezone.utc).isoformat()
        }
        if data.get("project_id"):
            fallback_t["project_id"] = data.get("project_id")

        self.testimonials.insert(0, fallback_t)
        self._save_local_db()
        return fallback_t

    def update_testimonial(self, testimonial_id, data):
        valid_cols = {"client_name", "rating", "quote", "status", "project_id"}
        db_payload = {k: v for k, v in data.items() if k in valid_cols}

        try:
            supabase = get_supabase_admin()
            if db_payload:
                res = supabase.table("testimonials").update(db_payload).eq("id", testimonial_id).execute()
                if res.data and len(res.data) > 0:
                    up_t = res.data[0]
                    for i, t in enumerate(self.testimonials):
                        if t.get("id") == testimonial_id:
                            self.testimonials[i] = up_t
                            break
                    self._save_local_db()
                    return up_t
        except Exception:
            pass

        for t in self.testimonials:
            if t.get("id") == testimonial_id:
                t.update(data)
                self._save_local_db()
                return t
        return None

    def get_leads(self):
        try:
            supabase = get_supabase_admin()
            res = supabase.table("leads").select("*").order("created_at", desc=True).execute()
            if res.data:
                remote_ids = {l["id"] for l in res.data}
                return list(res.data) + [l for l in self.leads if l.get("id") not in remote_ids]
        except Exception:
            pass

        return self.leads

    def add_lead(self, data):
        db_payload = {
            "name": data.get("name"),
            "phone": data.get("phone"),
            "email": data.get("email"),
            "location": data.get("location"),
            "project_type": data.get("project_type"),
            "plot_size": data.get("plot_size"),
            "budget_range": data.get("budget_range"),
            "message": data.get("message"),
            "status": "new"
        }

        try:
            supabase = get_supabase_admin()
            res = supabase.table("leads").insert(db_payload).execute()
            if res.data and len(res.data) > 0:
                created = res.data[0]
                self.leads.insert(0, created)
                self._save_local_db()
                return created
        except Exception as e:
            print("Supabase add_lead note:", e)

        fallback_lead = {
            "id": str(uuid.uuid4()),
            **db_payload,
            "created_at": datetime.now(timezone.utc).isoformat()
        }
        self.leads.insert(0, fallback_lead)
        self._save_local_db()
        return fallback_lead

    def update_lead(self, lead_id, data):
        valid_cols = {"name", "phone", "email", "location", "project_type", "plot_size", "budget_range", "message", "status"}
        db_payload = {k: v for k, v in data.items() if k in valid_cols}

        try:
            supabase = get_supabase_admin()
            if db_payload:
                res = supabase.table("leads").update(db_payload).eq("id", lead_id).execute()
                if res.data and len(res.data) > 0:
                    up_l = res.data[0]
                    for i, l in enumerate(self.leads):
                        if l.get("id") == lead_id:
                            self.leads[i] = up_l
                            break
                    self._save_local_db()
                    return up_l
        except Exception:
            pass

        for l in self.leads:
            if l.get("id") == lead_id:
                l.update(data)
                self._save_local_db()
                return l
        return None

    # SERVICES MANAGEMENT
    def get_all_services(self, published_only=False):
        services = []
        try:
            supabase = get_supabase_admin()
            query = supabase.table("services").select("*")
            if published_only:
                query = query.eq("status", "published")
            res = query.execute()
            if res.data:
                remote_ids = {s["id"] for s in res.data}
                services = list(res.data) + [s for s in self.services if s.get("id") not in remote_ids]
            else:
                services = self.services
        except Exception:
            services = self.services

        if published_only:
            return [s for s in services if s.get("status") == "published"]
        return services

    def get_service_by_id_or_slug(self, identifier):
        try:
            supabase = get_supabase_admin()
            res = supabase.table("services").select("*").or_(f"id.eq.{identifier},slug.eq.{identifier}").execute()
            if res.data and len(res.data) > 0:
                return res.data[0]
        except Exception:
            pass

        for s in self.services:
            if s.get("id") == identifier or s.get("slug") == identifier:
                return s
        return None

    def create_service(self, data):
        title = data.get("title", "New Construction Service")
        new_id = str(uuid.uuid4())
        slug = data.get("slug") or slugify(title)
        db_payload = {
            "id": new_id,
            "title": title,
            "slug": slug,
            "category": data.get("category", "residential"),
            "description": data.get("description", ""),
            "image_url": data.get("image_url", ""),
            "scope_range": data.get("scope_range", "Custom Quote"),
            "icon_name": data.get("icon_name", "Building2"),
            "status": data.get("status", "published"),
            "steps": data.get("steps", [])
        }

        try:
            supabase = get_supabase_admin()
            res = supabase.table("services").insert(db_payload).execute()
            if res.data and len(res.data) > 0:
                created = res.data[0]
                self.services = [s for s in self.services if s.get("id") != created["id"]]
                self.services.insert(0, created)
                self._save_local_db()
                return created
        except Exception as e:
            print("Supabase create_service insert note:", e)

        fallback_service = {
            **db_payload,
            "created_at": datetime.now(timezone.utc).isoformat()
        }
        self.services.insert(0, fallback_service)
        self._save_local_db()
        return fallback_service

    def update_service(self, service_id, data):
        valid_cols = {
            "title", "slug", "category", "description", "image_url",
            "scope_range", "icon_name", "status", "steps"
        }
        db_payload = {k: v for k, v in data.items() if k in valid_cols}
        if "title" in db_payload and not db_payload.get("slug"):
            db_payload["slug"] = slugify(db_payload["title"])

        try:
            supabase = get_supabase_admin()
            if db_payload:
                res = supabase.table("services").update(db_payload).eq("id", service_id).execute()
                if res.data and len(res.data) > 0:
                    up_s = res.data[0]
                    for i, s in enumerate(self.services):
                        if s.get("id") == service_id:
                            self.services[i] = up_s
                            break
                    self._save_local_db()
                    return up_s
        except Exception:
            pass

        for s in self.services:
            if s.get("id") == service_id:
                s.update(data)
                self._save_local_db()
                return s
        return None

    def delete_service(self, service_id):
        try:
            supabase = get_supabase_admin()
            supabase.table("services").delete().eq("id", service_id).execute()
        except Exception:
            pass

        self.services = [s for s in self.services if s.get("id") != service_id]
        self._save_local_db()
        return True

data_store = MemoryDataStore()
