from django.utils.text import slugify

def generate_unique_slug(model_class, value, slug_field_name="slug"):

    """
    Generates a unique slug for a model based on a value.
    """
    base_slug = slugify(value)
    slug = base_slug
    counter = 1
    while model_class.objects.filter(**{slug_field_name: slug}).exists():
        slug = f"{base_slug}-{counter}"
        counter +1

    return slug