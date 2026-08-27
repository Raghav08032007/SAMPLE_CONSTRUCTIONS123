import { createClient } from '@supabase/supabase-js';

const supabaseUrl = import.meta.env.VITE_SUPABASE_URL || 'https://ketsdmnghrzdjubeibvm.supabase.co';
const supabaseAnonKey = import.meta.env.VITE_SUPABASE_ANON_KEY || 'sb_publishable_5-z84UW07pfnolcLglB82w_wknc_aSy';

/**
 * Public Supabase Client (Anon Key Only).
 * Used for direct frontend database persistence and authentication.
 */
export const supabase = createClient(supabaseUrl, supabaseAnonKey);
