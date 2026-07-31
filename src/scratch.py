import inline_markdown
from textnode import TextType
from textnode import TextNode

link_node = TextNode("This is text with a link [to boot dev](https://www.boot.dev) and [to youtube](https://www.youtube.com/@bootdotdev)", TextType.TEXT,)
image_node = TextNode("This is text with an ![image](https://i.imgur.com/zjjcJKZ.png) and another ![second image](https://i.imgur.com/3elNhQu.png)",TextType.TEXT,)

link_nodes = inline_markdown.split_nodes_link([link_node])
image_nodes = inline_markdown.split_nodes_image([image_node])

print(link_nodes)
print(image_nodes)