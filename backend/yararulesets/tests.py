# yararuleset/tests.py
from django.test import TestCase
from django.urls import reverse
from rest_framework.test import APITestCase
from rest_framework import status
from .models import YaraRuleSet
from .serializers import YaraRuleSetSerializer


class YaraRuleSetModelTest(TestCase):
    """Test YaraRuleSet model"""
    
    def setUp(self):
        self.ruleset_data = {
            'name': 'Test Malware Rules',
            'description': 'Test ruleset for malware detection',
            'is_default': False
        }
    
    def test_create_yara_ruleset(self):
        """Test creating a YaraRuleSet"""
        ruleset = YaraRuleSet.objects.create(**self.ruleset_data)
        
        self.assertEqual(ruleset.name, 'Test Malware Rules')
        self.assertEqual(ruleset.description, 'Test ruleset for malware detection')
        self.assertFalse(ruleset.is_default)
        self.assertIsNotNone(ruleset.created_at)
        self.assertIsNotNone(ruleset.updated_at)
        self.assertIsNone(ruleset.compiled_rules)
    
    def test_yara_ruleset_str_method(self):
        """Test string representation of YaraRuleSet"""
        ruleset = YaraRuleSet.objects.create(**self.ruleset_data)
        self.assertEqual(str(ruleset), 'Test Malware Rules')
    
    def test_unique_name_constraint(self):
        """Test that YaraRuleSet names must be unique"""
        YaraRuleSet.objects.create(**self.ruleset_data)
        
        with self.assertRaises(Exception):
            YaraRuleSet.objects.create(**self.ruleset_data)
    
    def test_default_ruleset_behavior(self):
        """Test default ruleset behavior"""
        # Create first default ruleset
        ruleset1 = YaraRuleSet.objects.create(
            name='Default Rules 1',
            description='First default',
            is_default=True
        )
        self.assertTrue(ruleset1.is_default)
        
        # Create second default ruleset
        ruleset2 = YaraRuleSet.objects.create(
            name='Default Rules 2', 
            description='Second default',
            is_default=True
        )
        
        # Both should exist but check default behavior
        self.assertTrue(YaraRuleSet.objects.filter(name='Default Rules 1').exists())
        self.assertTrue(YaraRuleSet.objects.filter(name='Default Rules 2').exists())


class YaraRuleSetSerializerTest(TestCase):
    """Test YaraRuleSet serializer"""
    
    def setUp(self):
        self.ruleset_data = {
            'name': 'Test API Rules',
            'description': 'Test ruleset for API',
            'is_default': False
        }
    
    def test_serializer_create(self):
        """Test creating YaraRuleSet via serializer"""
        serializer = YaraRuleSetSerializer(data=self.ruleset_data)
        self.assertTrue(serializer.is_valid())
        
        ruleset = serializer.save()
        self.assertEqual(ruleset.name, 'Test API Rules')
        self.assertEqual(ruleset.description, 'Test ruleset for API')
    
    def test_serializer_validation(self):
        """Test serializer validation"""
        # Test missing required fields
        invalid_data = {'description': 'Missing name'}
        serializer = YaraRuleSetSerializer(data=invalid_data)
        self.assertFalse(serializer.is_valid())
        self.assertIn('name', serializer.errors)
    
    def test_serializer_fields(self):
        """Test that serializer includes all expected fields"""
        ruleset = YaraRuleSet.objects.create(**self.ruleset_data)
        serializer = YaraRuleSetSerializer(ruleset)
        
        expected_fields = ['id', 'name', 'description', 'is_default', 'created_at', 'updated_at', 'compiled_rules']
        for field in expected_fields:
            self.assertIn(field, serializer.data)


class YaraRuleSetAPITest(APITestCase):
    """Test YaraRuleSet API endpoints"""
    
    def setUp(self):
        self.ruleset = YaraRuleSet.objects.create(
            name='Test API Ruleset',
            description='Test ruleset for API testing',
            is_default=False
        )
        self.create_data = {
            'name': 'New Ruleset',
            'description': 'New ruleset via API',
            'is_default': False
        }
    
    def test_get_yara_rulesets_list(self):
        """Test GET /yararulesets/"""
        url = reverse('yararuleset-list')
        response = self.client.get(url)
        
        self.assertEqual(response.status_code, status.HTTP_200_OK)
        self.assertEqual(len(response.data), 1)
        self.assertEqual(response.data[0]['name'], 'Test API Ruleset')
    
    def test_get_yara_ruleset_detail(self):
        """Test GET /yararulesets/{id}/"""
        url = reverse('yararuleset-detail', kwargs={'pk': self.ruleset.pk})
        response = self.client.get(url)
        
        self.assertEqual(response.status_code, status.HTTP_200_OK)
        self.assertEqual(response.data['name'], 'Test API Ruleset')
        self.assertEqual(response.data['id'], self.ruleset.id)
    
    def test_create_yara_ruleset(self):
        """Test POST /yararulesets/"""
        url = reverse('yararuleset-list')
        response = self.client.post(url, self.create_data, format='json')
        
        self.assertEqual(response.status_code, status.HTTP_201_CREATED)
        self.assertEqual(response.data['name'], 'New Ruleset')
        
        # Verify it was created in database
        self.assertTrue(YaraRuleSet.objects.filter(name='New Ruleset').exists())
    
    def test_update_yara_ruleset(self):
        """Test PUT /yararulesets/{id}/"""
        url = reverse('yararuleset-detail', kwargs={'pk': self.ruleset.pk})
        update_data = {
            'name': 'Updated Ruleset',
            'description': 'Updated description',
            'is_default': True
        }
        response = self.client.put(url, update_data, format='json')
        
        self.assertEqual(response.status_code, status.HTTP_200_OK)
        self.assertEqual(response.data['name'], 'Updated Ruleset')
        
        # Verify it was updated in database
        self.ruleset.refresh_from_db()
        self.assertEqual(self.ruleset.name, 'Updated Ruleset')
        self.assertTrue(self.ruleset.is_default)
    
    def test_partial_update_yara_ruleset(self):
        """Test PATCH /yararulesets/{id}/"""
        url = reverse('yararuleset-detail', kwargs={'pk': self.ruleset.pk})
        patch_data = {'description': 'Partially updated description'}
        response = self.client.patch(url, patch_data, format='json')
        
        self.assertEqual(response.status_code, status.HTTP_200_OK)
        self.assertEqual(response.data['description'], 'Partially updated description')
        
        # Verify name wasn't changed
        self.assertEqual(response.data['name'], 'Test API Ruleset')
    
    def test_delete_yara_ruleset(self):
        """Test DELETE /yararulesets/{id}/"""
        url = reverse('yararuleset-detail', kwargs={'pk': self.ruleset.pk})
        response = self.client.delete(url)
        
        self.assertEqual(response.status_code, status.HTTP_204_NO_CONTENT)
        
        # Verify it was deleted from database
        self.assertFalse(YaraRuleSet.objects.filter(pk=self.ruleset.pk).exists())
    
    def test_create_duplicate_name_error(self):
        """Test creating ruleset with duplicate name returns 409"""
        url = reverse('yararuleset-list')
        duplicate_data = {
            'name': 'Test API Ruleset',  # Same name as existing
            'description': 'Duplicate name test'
        }
        response = self.client.post(url, duplicate_data, format='json')
        
        self.assertEqual(response.status_code, status.HTTP_409_CONFLICT)
    
    def test_get_nonexistent_ruleset(self):
        """Test GET request for non-existent ruleset"""
        url = reverse('yararuleset-detail', kwargs={'pk': 9999})
        response = self.client.get(url)
        
        self.assertEqual(response.status_code, status.HTTP_404_NOT_FOUND)