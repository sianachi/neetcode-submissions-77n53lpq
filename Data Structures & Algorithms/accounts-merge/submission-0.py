class Solution:
    def accountsMerge(self, accounts: List[List[str]]) -> List[List[str]]:
        hm = {}
        output = []

        for account in accounts:
            owner = account[0]
            emails = set(account[1:])

            if owner not in hm:
                hm[owner] = []
            
            current_group = []

            for group in hm[owner]:
                if emails & group:
                    emails.update(group)
                else:
                    current_group.append(group)
            
            current_group.append(emails)
            hm[owner] = current_group

        for key, groups in hm.items():
            for emails in groups:
                current = [key] + sorted(emails)
                output.append(current)

        return output