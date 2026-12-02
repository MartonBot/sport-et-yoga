--[[ Filtre pandoc : rend internes les liens entre fichiers de chapitre.

Dans les chapitres, la table des matières et la liste des illustrations
pointent vers d'autres fichiers (« 18-XIV-asanas.txt#figure-9 »). Une fois
tous les chapitres réunis dans l'EPUB, ces liens n'ont plus de cible :
- « fichier.txt#ancre » devient « #ancre » ;
- « fichier.txt » devient un lien vers le premier titre de ce fichier.
Pandoc répartit ensuite ces liens internes entre les fichiers XHTML de l'EPUB.
]]

local dir = "chapters/"
local first_header = {}

-- Identifiant du premier titre d'un fichier de chapitre (mis en cache).
local function header_id(file)
  if first_header[file] == nil then
    first_header[file] = false
    local fh = io.open(dir .. file, "r")
    if fh then
      local doc = pandoc.read(fh:read("a"), "markdown")
      fh:close()
      for _, block in ipairs(doc.blocks) do
        if block.t == "Header" then
          first_header[file] = block.identifier
          break
        end
      end
    end
  end
  return first_header[file]
end

function Link(link)
  local file, anchor = link.target:match("^([^/#:]+%.txt)#?(.*)$")
  if not file then
    return nil
  end
  if anchor ~= "" then
    link.target = "#" .. anchor
  else
    local id = header_id(file)
    if id then
      link.target = "#" .. id
    else
      io.stderr:write("epub-links.lua : pas de titre trouvé dans " .. file .. "\n")
    end
  end
  return link
end
