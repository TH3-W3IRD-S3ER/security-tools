story = {
         "title": "Highways get safer",
         "section": "Politics",
         "breaking": False
}

print(story["title"])
print(story["section"])

story["section"] = "Security"
story["author"] = "Temi"

print(story)

for key in story:
    print(key, "->", story[key])
