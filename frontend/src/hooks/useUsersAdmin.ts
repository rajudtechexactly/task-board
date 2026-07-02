import { useMutation, useQuery, useQueryClient } from "@tanstack/react-query";
import { usersApi } from "../services/endpoints";
import type { Role } from "../types";

export function useManagedUsers(enabled: boolean) {
  return useQuery({
    queryKey: ["users", "manage"],
    queryFn: usersApi.manage,
    enabled,
  });
}

export function useChangeRole() {
  const qc = useQueryClient();
  return useMutation({
    mutationFn: ({ userId, role }: { userId: number; role: Role }) =>
      usersApi.changeRole(userId, role),
    onSuccess: () => {
      qc.invalidateQueries({ queryKey: ["users", "manage"] });
      qc.invalidateQueries({ queryKey: ["users"] });
    },
  });
}
