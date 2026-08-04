import { useEffect, useState } from "react";
import { AuthContext } from "./AuthContextObject";
import { getCurrentUserId, getCurrentUserRole } from "./auth";
import { apiGet } from "./api";

export function AuthProvider({ children }) {
  const [user, setUser] = useState(null);
  const [loading, setLoading] = useState(true);

  useEffect(() => {
    async function loadUser() {
      const userId = getCurrentUserId();
      const role = getCurrentUserRole();

      if (!userId) {
        setLoading(false);
        return;
      }

      try {
        const allUsers = await apiGet("/users/");
        const match = allUsers.find((u) => u.id === userId);
        setUser(match ? { ...match, role } : null);
      } catch {
        setUser(null);
      } finally {
        setLoading(false);
      }
    }
    loadUser();
  }, []);

  return (
    <AuthContext.Provider value={{ user, loading }}>
      {children}
    </AuthContext.Provider>
  );
}
