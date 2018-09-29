#coding: utf-8

def markdown_append_return(md_path):
    src_fd = open(md_path, "r")
    dst_fd = open(md_path + ".md", "w")

    patten = ["* ", "##", "<a", "<p", "  ", "--"]

    result = []
    for line in src_fd.readlines():
        line = line[:-1]
        if len(line) > 2:
            if line[0:2] in patten:
                new_line = line
            else:
                new_line = line + "<br>"
        else:
            new_line = line
        result.append(new_line + "\n")
    dst_fd.writelines(result)
    src_fd.close()
    dst_fd.close()

def markdown_remove_return(md_path):
    src_fd = open(md_path, "r")
    dst_fd = open(md_path + ".md", "w")

    doc = src_fd.read()
    doc.replace("<br>", "")
    doc = dst_fd.write(doc)

    src_fd.close()
    dst_fd.close()

markdown_append_return(u"ICA AT指令集测试规范.md")
