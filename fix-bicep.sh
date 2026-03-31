#!/bin/bash

# Backup
cp infra/main.bicep infra/main.bicep.backup

# Fix 1: Comment out searchRoleUser modules (lines 699-750)
sed -i '' '/^module searchRoleUser/,/^}/s/^/\/\/ /' infra/main.bicep
sed -i '' '/^module searchContribRoleUser/,/^}/s/^/\/\/ /' infra/main.bicep  
sed -i '' '/^module searchSvcContribRoleUser/,/^}/s/^/\/\/ /' infra/main.bicep

# Fix 2: Comment out searchRoleBackend module
sed -i '' '/^module searchRoleBackend/,/^}/s/^/\/\/ /' infra/main.bicep

# Fix 3: Comment out entire functions module (requires search)
sed -i '' '/^module functions.*useCloudIngestion/,/^}/s/^/\/\/ /' infra/main.bicep

echo "Fixes applied! Check infra/main.bicep"
