/**
 * supabase-api.ts
 * Central Supabase direct API layer — replaces the entire Flask backend.
 * All database operations go through the Supabase JS client using RLS policies for security.
 */

import { supabase } from './supabase';

// ─────────────────────────────────────────────
// TYPES
// ─────────────────────────────────────────────
export interface Project {
  id: string;
  title: string;
  slug: string;
  category: 'residential' | 'commercial' | 'renovation';
  location?: string;
  plot_size?: number;
  built_up_area?: number;
  duration_months?: number;
  budget_range?: string;
  client_name?: string;
  completion_date?: string;
  description?: string;
  status: 'draft' | 'published';
  is_featured?: boolean;
  sort_order?: number;
  lat?: number;
  lng?: number;
  map_url?: string;
  created_at?: string;
  updated_at?: string;
  project_images?: ProjectImage[];
  similar_projects?: Project[];
}

export interface ProjectImage {
  id: string;
  project_id: string;
  image_url: string;
  image_type: 'gallery' | 'before' | 'after' | 'cover';
  is_cover?: boolean;
  sort_order?: number;
  created_at?: string;
}

export interface Service {
  id: string;
  title: string;
  slug: string;
  category: 'residential' | 'commercial' | 'renovation' | 'industrial';
  description?: string;
  image_url?: string;
  scope_range?: string;
  icon_name?: string;
  status: 'draft' | 'published';
  steps?: any[];
  created_at?: string;
}

export interface Testimonial {
  id: string;
  project_id?: string;
  client_name: string;
  rating: number;
  quote: string;
  status: 'pending' | 'approved' | 'rejected';
  submitted_at?: string;
  projects?: { title: string; category?: string };
}

export interface Lead {
  id: string;
  name: string;
  phone: string;
  email?: string;
  plot_size?: number;
  budget_range?: string;
  location?: string;
  project_type?: string;
  message?: string;
  status: 'new' | 'contacted' | 'converted';
  created_at?: string;
}

export interface Post {
  id: string;
  title: string;
  slug: string;
  cover_image?: string;
  body?: string;
  status: 'draft' | 'published';
  published_at?: string;
  created_at?: string;
}

// ─────────────────────────────────────────────
// ESTIMATOR (Pure JS — no server needed)
// ─────────────────────────────────────────────
export const PRICING_CONFIG: Record<string, Record<string, { min: number; max: number }>> = {
  residential: {
    basic:    { min: 1800, max: 2100 },
    standard: { min: 2200, max: 2600 },
    premium:  { min: 2800, max: 3500 },
  },
  commercial: {
    basic:    { min: 2400, max: 2800 },
    standard: { min: 2900, max: 3400 },
    premium:  { min: 3600, max: 4500 },
  },
  renovation: {
    basic:    { min: 1200, max: 1500 },
    standard: { min: 1600, max: 2000 },
    premium:  { min: 2200, max: 2800 },
  },
};

export function calculateEstimate(plotSize: number, constructionType: string, finishTier: string) {
  const typeConfig = PRICING_CONFIG[constructionType] || PRICING_CONFIG.residential;
  const tierConfig = typeConfig[finishTier] || typeConfig.standard;
  return {
    min_estimate: plotSize * tierConfig.min,
    max_estimate: plotSize * tierConfig.max,
    rate_per_sqft_min: tierConfig.min,
    rate_per_sqft_max: tierConfig.max,
  };
}

// ─────────────────────────────────────────────
// AUTH
// ─────────────────────────────────────────────
export async function signInAdmin(email: string, password: string) {
  const { data, error } = await supabase.auth.signInWithPassword({ email, password });
  if (error) throw error;
  return data;
}

export async function signOut() {
  localStorage.removeItem('admin_token');
  localStorage.removeItem('admin_user');
  sessionStorage.removeItem('admin_token');
  sessionStorage.removeItem('admin_user');
  try {
    await supabase.auth.signOut();
  } catch (err) {
    // Ignore signout network errors
  }
}

export async function getCurrentSession() {
  const { data } = await supabase.auth.getSession();
  return data.session;
}

// ─────────────────────────────────────────────
// PROJECTS — PUBLIC
// ─────────────────────────────────────────────
export async function getPublicProjects(options?: { category?: string; featured?: boolean }) {
  let query = supabase
    .from('projects')
    .select('*, project_images(*)')
    .eq('status', 'published')
    .order('sort_order', { ascending: true });

  if (options?.category) query = query.eq('category', options.category);
  if (options?.featured) query = query.eq('is_featured', true);

  const { data, error } = await query;
  if (error) throw error;
  return data as Project[];
}

export async function getProjectBySlug(slug: string) {
  const { data, error } = await supabase
    .from('projects')
    .select('*, project_images(*)')
    .eq('slug', slug)
    .single();
  if (error) throw error;
  return data as Project;
}

// ─────────────────────────────────────────────
// PROJECTS — ADMIN
// ─────────────────────────────────────────────
export async function getAdminProjects() {
  const { data, error } = await supabase
    .from('projects')
    .select('*, project_images(*)')
    .order('created_at', { ascending: false });
  if (error) throw error;
  return data as Project[];
}

export async function getAdminProjectById(id: string) {
  const { data, error } = await supabase
    .from('projects')
    .select('*, project_images(*)')
    .eq('id', id)
    .single();
  if (error) throw error;
  return data as Project;
}

function generateSlug(title: string): string {
  return title.toLowerCase().trim()
    .replace(/[^a-z0-9\s-]/g, '')
    .replace(/[\s_-]+/g, '-')
    .replace(/^-+|-+$/g, '');
}

export async function createProject(data: Partial<Project>) {
  const slug = data.slug || generateSlug(data.title || '');
  const { data: project, error } = await supabase
    .from('projects')
    .insert([{ ...data, slug }])
    .select()
    .single();
  if (error) throw error;
  return project as Project;
}

export async function updateProject(id: string, data: Partial<Project>) {
  const { data: project, error } = await supabase
    .from('projects')
    .update({ ...data, updated_at: new Date().toISOString() })
    .eq('id', id)
    .select()
    .single();
  if (error) throw error;
  return project as Project;
}

export async function deleteProject(id: string) {
  const { error } = await supabase.from('projects').delete().eq('id', id);
  if (error) throw error;
}

// ─────────────────────────────────────────────
// PROJECT IMAGES
// ─────────────────────────────────────────────
export async function addProjectImageUrl(
  projectId: string,
  imageUrl: string,
  imageType: 'gallery' | 'cover' | 'before' | 'after' = 'gallery'
) {
  const { data, error } = await supabase
    .from('project_images')
    .insert([{ project_id: projectId, image_url: imageUrl, image_type: imageType }])
    .select()
    .single();
  if (error) throw error;
  return data as ProjectImage;
}

export async function uploadProjectImage(
  projectId: string,
  file: File,
  imageType: 'gallery' | 'cover' | 'before' | 'after' = 'gallery'
) {
  const ext = file.name.split('.').pop();
  const fileName = `${projectId}/${Date.now()}.${ext}`;

  const { error: uploadError } = await supabase.storage
    .from('project-images')
    .upload(fileName, file, { upsert: true });

  if (uploadError) {
    // Fallback: convert to base64 data URL if storage upload fails
    return new Promise<ProjectImage>((resolve, reject) => {
      const reader = new FileReader();
      reader.onloadend = async () => {
        try {
          const img = await addProjectImageUrl(projectId, reader.result as string, imageType);
          resolve(img);
        } catch (e) { reject(e); }
      };
      reader.readAsDataURL(file);
    });
  }

  const { data: urlData } = supabase.storage.from('project-images').getPublicUrl(fileName);
  return addProjectImageUrl(projectId, urlData.publicUrl, imageType);
}

export async function setCoverImage(projectId: string, imageId: string) {
  // Reset all images to gallery
  await supabase
    .from('project_images')
    .update({ image_type: 'gallery' })
    .eq('project_id', projectId)
    .neq('image_type', 'before')
    .neq('image_type', 'after');

  // Set selected as cover
  const { data, error } = await supabase
    .from('project_images')
    .update({ image_type: 'cover' })
    .eq('id', imageId)
    .select()
    .single();
  if (error) throw error;
  return data;
}

export async function deleteProjectImage(imageId: string) {
  const { error } = await supabase.from('project_images').delete().eq('id', imageId);
  if (error) throw error;
}

// ─────────────────────────────────────────────
// SERVICES — PUBLIC & ADMIN
// ─────────────────────────────────────────────
export async function getPublicServices() {
  const { data, error } = await supabase
    .from('services')
    .select('*')
    .eq('status', 'published')
    .order('created_at', { ascending: false });
  if (error) throw error;
  return data as Service[];
}

export async function getAllServices() {
  const { data, error } = await supabase
    .from('services')
    .select('*')
    .order('created_at', { ascending: false });
  if (error) throw error;
  return data as Service[];
}

export async function getServiceById(id: string) {
  const { data, error } = await supabase
    .from('services')
    .select('*')
    .eq('id', id)
    .single();
  if (error) throw error;
  return data as Service;
}

export async function createService(data: Partial<Service>) {
  const slug = data.slug || generateSlug(data.title || '');
  const { data: service, error } = await supabase
    .from('services')
    .insert([{ ...data, slug }])
    .select()
    .single();
  if (error) throw error;
  return service as Service;
}

export async function updateService(id: string, data: Partial<Service>) {
  const { data: service, error } = await supabase
    .from('services')
    .update(data)
    .eq('id', id)
    .select()
    .single();
  if (error) throw error;
  return service as Service;
}

export async function deleteService(id: string) {
  const { error } = await supabase.from('services').delete().eq('id', id);
  if (error) throw error;
}

// ─────────────────────────────────────────────
// TESTIMONIALS
// ─────────────────────────────────────────────
export async function getApprovedTestimonials() {
  const { data, error } = await supabase
    .from('testimonials')
    .select('*, projects(title)')
    .eq('status', 'approved')
    .order('submitted_at', { ascending: false });
  if (error) throw error;
  return data as Testimonial[];
}

export async function getAllTestimonials() {
  const { data, error } = await supabase
    .from('testimonials')
    .select('*, projects(title)')
    .order('submitted_at', { ascending: false });
  if (error) throw error;
  return data as Testimonial[];
}

export async function submitTestimonial(data: {
  client_name: string;
  rating: number;
  quote: string;
  project_id?: string;
  status?: 'pending' | 'approved' | 'rejected';
}) {
  const { data: t, error } = await supabase
    .from('testimonials')
    .insert([{ ...data, status: 'pending' }]);
  if (error) throw error;
  return null as unknown as Testimonial;
}

export async function updateTestimonial(id: string, data: Partial<Testimonial>) {
  const { data: t, error } = await supabase
    .from('testimonials')
    .update(data)
    .eq('id', id)
    .select()
    .single();
  if (error) throw error;
  return t as Testimonial;
}

// ─────────────────────────────────────────────
// LEADS
// ─────────────────────────────────────────────
export async function submitLead(data: Partial<Lead>) {
  const { data: lead, error } = await supabase
    .from('leads')
    .insert([{ ...data, status: 'new' }]);
  if (error) throw error;
  return null as unknown as Lead;
}

export async function getLeads() {
  const { data, error } = await supabase
    .from('leads')
    .select('*')
    .order('created_at', { ascending: false });
  if (error) throw error;
  return data as Lead[];
}

export async function updateLead(id: string, data: Partial<Lead>) {
  const { data: lead, error } = await supabase
    .from('leads')
    .update(data)
    .eq('id', id)
    .select()
    .single();
  if (error) throw error;
  return lead as Lead;
}

export function exportLeadsCSV(leads: Lead[]) {
  const headers = ['Name', 'Phone', 'Email', 'Location', 'Project Type', 'Plot Size', 'Budget', 'Message', 'Status', 'Date'];
  const rows = leads.map(l => [
    l.name, l.phone, l.email || '', l.location || '',
    l.project_type || '', l.plot_size || '', l.budget_range || '',
    (l.message || '').replace(/,/g, ';'),
    l.status, l.created_at ? new Date(l.created_at).toLocaleDateString() : ''
  ]);
  const csv = [headers, ...rows].map(r => r.join(',')).join('\n');
  const blob = new Blob([csv], { type: 'text/csv' });
  const url = URL.createObjectURL(blob);
  const a = document.createElement('a');
  a.href = url;
  a.download = `leads-${new Date().toISOString().slice(0, 10)}.csv`;
  a.click();
  URL.revokeObjectURL(url);
}

// ─────────────────────────────────────────────
// BLOG POSTS
// ─────────────────────────────────────────────
export async function getPublishedPosts() {
  const { data, error } = await supabase
    .from('posts')
    .select('*')
    .eq('status', 'published')
    .order('published_at', { ascending: false });
  if (error) throw error;
  return data as Post[];
}

export async function getPostBySlug(slug: string) {
  const { data, error } = await supabase
    .from('posts')
    .select('*')
    .eq('slug', slug)
    .eq('status', 'published')
    .single();
  if (error) throw error;
  return data as Post;
}
