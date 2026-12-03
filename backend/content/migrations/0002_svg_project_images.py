import re

from django.db import migrations

OLD_IMAGE = re.compile(r"^/images/projects/IA_([\w-]+)\.webp$")


def use_svg_images(apps, schema_editor):
    Project = apps.get_model("content", "Project")
    for project in Project.objects.exclude(image=""):
        match = OLD_IMAGE.match(project.image)
        if match:
            project.image = f"/images/projects/{match.group(1).lower()}.svg"
            project.save(update_fields=["image"])


class Migration(migrations.Migration):
    dependencies = [("content", "0001_initial")]

    operations = [migrations.RunPython(use_svg_images, migrations.RunPython.noop)]
