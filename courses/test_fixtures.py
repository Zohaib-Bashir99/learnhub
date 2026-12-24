from .models import Course,Enrollment

# Create your tests here.


def test_sample_data_is_build(enrolled):
    assert Course.objects.count() == 2
    assert Enrollment.objects.count() == 3
