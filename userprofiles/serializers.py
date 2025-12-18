from rest_framework import serializers
from .models import Profile, Link, Template
from .utils.base64_image import base64_to_image


class LinkSerializer(serializers.ModelSerializer):
    id = serializers.IntegerField(required=False)

    class Meta:
        model = Link
        fields = ['id', 'label', 'url', 'icon', 'order']


class ProfileSerializer(serializers.ModelSerializer):
    links = LinkSerializer(many=True, required=False)
    image = serializers.CharField(required=False, allow_null=True)  # 🔥 Accept Base64 as text
    template = serializers.PrimaryKeyRelatedField(queryset=Template.objects.all(), allow_null=True, required=False)

    class Meta:
        model = Profile
        fields = ['id', 'template', 'title', 'description', 'image', 'slug', 'links', 'created_at', 'updated_at']
        read_only_fields = ['id', 'slug', 'created_at', 'updated_at']

    def create(self, validated_data):
        links_data = validated_data.pop('links', [])

        # 🔥 Convert Base64 → ImageFile
        if "image" in validated_data and validated_data["image"]:
            validated_data["image"] = base64_to_image(validated_data["image"])
        else:
            validated_data["image"] = None

        profile = Profile.objects.create(**validated_data)

        # Create linked links
        for i, link in enumerate(links_data):
            Link.objects.create(profile=profile, order=i, **link)

        return profile

    def update(self, instance, validated_data):
        links_data = validated_data.pop('links', None)

        # 🔥 Convert Base64 to file if a new image is sent
        if "image" in validated_data:
            new_img = validated_data.pop("image")

            if new_img:
                instance.image = base64_to_image(new_img)  # Base64 → file
            else:
                instance.image = None  # allow removing image

        # update other fields
        for attr, val in validated_data.items():
            setattr(instance, attr, val)

        instance.save()

        # Replace links if provided
        if links_data is not None:
            instance.links.all().delete()
            for i, link in enumerate(links_data):
                Link.objects.create(profile=instance, order=i, **link)

        return instance
