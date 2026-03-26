import os
import re

base = "c:/Users/VIVEK A/Downloads/royal-cake-paradise-63-main (1)/royal-cake-paradise-63-main/src/pages/admin"

def replace_in_file(filename, old, new):
    path = os.path.join(base, filename)
    if not os.path.exists(path): return
    with open(path, "r", encoding='utf-8') as f:
        content = f.read()
    content = content.replace(old, new)
    with open(path, "w", encoding='utf-8') as f:
        f.write(content)

def re_sub_in_file(filename, pattern, replacement):
    path = os.path.join(base, filename)
    if not os.path.exists(path): return
    with open(path, "r", encoding='utf-8') as f:
        content = f.read()
    content = re.sub(pattern, replacement, content)
    with open(path, "w", encoding='utf-8') as f:
        f.write(content)

# AdminLogin.tsx
re_sub_in_file("AdminLogin.tsx", 
               r"import \{ supabase \} from \"@/integrations/supabase/client\";", 
               r"import { adminLogin, verifyAdminSession } from '@/lib/api';")
re_sub_in_file("AdminLogin.tsx",
               r"const \{ data: \{ session \} \} = await supabase\.auth\.getSession\(\);\s*if \(session\) \{.*?(navigate\(\"/admin/dashboard\"\);\s*)\}\s*\}",
               r"try { await verifyAdminSession(); navigate('/admin/dashboard'); } catch (e) { }", flags=re.DOTALL)
# It's safer to just replace checkSession manually here:
with open(os.path.join(base, "AdminLogin.tsx"), "r", encoding="utf-8") as f:
    login_text = f.read()
login_text = re.sub(r"const checkSession = async \(\) => \{.+?checkSession\(\);", """const checkSession = async () => {
      try {
        await verifyAdminSession();
        navigate('/admin/dashboard');
      } catch (e) {}
    };
    checkSession();""", login_text, flags=re.DOTALL)
login_text = re.sub(r"const \{ data, error \} = await supabase\.auth\.signInWithPassword\(\{.+?password,?\s*\}\);", "await adminLogin({ email: email.trim(), password });", login_text, flags=re.DOTALL)
login_text = re.sub(r"if \(error\) throw error;", "", login_text)
login_text = re.sub(r"// Verify admin role.+?throw new Error\(\"Access denied.*\"\);", "", login_text, flags=re.DOTALL)

with open(os.path.join(base, "AdminLogin.tsx"), "w", encoding="utf-8") as f:
    f.write(login_text)

# AdminLayout.tsx
with open(os.path.join(base, "AdminLayout.tsx"), "r", encoding="utf-8") as f:
    layout_text = f.read()
layout_text = layout_text.replace('import { supabase } from "@/integrations/supabase/client";', 'import { verifyAdminSession, adminLogout } from "@/lib/api";')
layout_text = re.sub(r"const checkAuth = async \(\) => \{.+?setLoading\(false\);\s*\};", """const checkAuth = async () => {
      try {
        await verifyAdminSession();
        setLoading(false);
      } catch (e) {
        toast.error("Access denied. Admin role required.");
        navigate("/admin/login");
      }
    };""", layout_text, flags=re.DOTALL)
layout_text = re.sub(r"// Listen for auth state changes.+?return \(\) => subscription\.unsubscribe\(\);", "", layout_text, flags=re.DOTALL)
layout_text = layout_text.replace("await supabase.auth.signOut();", "await adminLogout();")
with open(os.path.join(base, "AdminLayout.tsx"), "w", encoding="utf-8") as f:
    f.write(layout_text)

# AdminDashboard.tsx
with open(os.path.join(base, "AdminDashboard.tsx"), "r", encoding="utf-8") as f:
    dash_text = f.read()
dash_text = dash_text.replace('import { supabase } from "@/integrations/supabase/client";', 'import { fetchAdminStats } from "@/lib/api";')
dash_text = re.sub(r"const \[.+?\] = await Promise\.all\(\[\s*supabase\.from.*?\n\s*\]\);", "const data = await fetchAdminStats();", dash_text, flags=re.DOTALL)
dash_text = re.sub(r"const orders = ordersData \|\| \[\];.*?usersCount \|\| 0,\s*\}\);", """setStats({
        products: data.totalProducts,
        orders: data.totalOrders,
        revenue: data.totalRevenue,
        pendingOrders: data.pendingOrders,
        completedOrders: data.completedOrders,
        cancelledOrders: data.cancelledOrders,
        users: data.totalUsers,
      });""", dash_text, flags=re.DOTALL)
dash_text = dash_text.replace("setRecentOrders(orders.slice(0, 8));", "setRecentOrders([]); // fetched separately if needed")
with open(os.path.join(base, "AdminDashboard.tsx"), "w", encoding="utf-8") as f:
    f.write(dash_text)

print("Replaced successfully!")
